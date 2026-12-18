from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from urllib.parse import urlparse
from collections import Counter
from .forms import CustomUserCreationForm
from django.contrib.auth import login, logout
from .forms import CustomAuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Profil
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .forms import ActualizareDateForm
from django.contrib import messages
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from .models import Produs, Brand, Categorie, Oferta, Eveniment

#Lab 1 - ex 4
# def get_ip(request):
#   req_headers = request.META
#   string_ip = request.META.get('HTTP_X_FORWARDED_FOR')
#   if string_ip:
#     return string_ip.split(',')[-1].strip()
#   else:
#     return request.META.get('REMOTE_ADDR')

def index(request):
  #Lab 1 - ex 2
  # return HttpResponse( "Proiectul reprezinta un magazin online specializat in comercializarea gentilor. "
  #     "Site-ul va prezenta mai multe categorii de produse, potrivite pentru orice ocazie "
  #   )
  #Lab 2 - Task 2 - ex 3
  #Curs 8
  mesaje = []
  if request.user.is_authenticated:
    if request.user.has_perm("genti.view_produs"):
      mesaje.append("Ai permisiunea de vizualizare a produselor.")
    if request.user.has_perm("genti.change_produs"):
      mesaje.append("Ai permisiunea de modificare a produselor.")
  return render(request, "genti/index.html", {"mesaje": mesaje})

#Lab 1 - ex 3
zile_saptamana = ["Luni", "Marti", "Miercuri", "Joi", "Vineri", "Sambata", "Duminica"]
luni_an = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie", "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]

def info(request):
  #Lab 1 - ex 4
  accesare = request.accesare
  #Lab 1 - ex 2
  # data_curenta = datetime.now()  #an, luna, zi, ora, min, sec
  # ora = data_curenta.strftime("%H:%M:%S")
  # data = f"{zile_saptamana[data_curenta.weekday()]}, {data_curenta.day} {luni_an[data_curenta.month - 1]} {data_curenta.year}"
  #Lab 1 - ex 7
  data = accesare.data()
  #Lab 1 - ex 10
  data_param_val = request.GET.get("data", "")
  informatii_data_ora = accesare.data(data_param = data_param_val)
  # return HttpResponse(
  #   f"""
  #   <html>
  #     <head>
  #       <title> Informatii despre server </title>
  #     </head>
  #     <body>
  #       <h1> Informatii despre server </h1>
  #       {informatii_data_ora}
  #     </body>
  #   </html>
  #   """
  # )
  #Lab 2 - Task 2 - ex 7
  return render(request, "genti/info.html", {"informatii_data_ora": informatii_data_ora,})

#Lab 2 - Task 1 - ex 1
lista_accesari = []

#Lab 1 - ex 4
class Accesare:
  cnt_id = 0
  def __init__(self, ip_client, url, parametri=None):    #self = obj nou creat de tip Accesare
    Accesare.cnt_id += 1
    self.id = Accesare.cnt_id
    self.ip_client = ip_client
    self._url = url
    self.parametri = parametri if parametri is not None else {}
    self._data = datetime.now()
  #Lab 1 - ex 5
  def lista_parametri(self):
    lista = []
    for nume in self.parametri:
      valoare = self.parametri.get(nume)
      if valoare == "":
        valoare = None
      lista.append((nume, valoare))
    return lista
  #Lab 1 - ex 6
  def url(self):
    return self._url
  def pagina(self):
    # string_url = self._url.split("/")
    # nume_pag = "/" + string_url[4]
    # return nume_pag
    #Lab 2 - Task 1 - ex 5
    cale = urlparse(self._url).path
    if cale.startswith("/genti"):
        cale = cale[len("/genti"):]
    return cale if cale else "/"
  #Lab 1 - ex 7
  def data(self, format = "%A, %-d %B %Y, %H:%M:%S", data_param=""):   #%A=nume zi, %B=nume luna
    data_curenta = self._data
    #Lab 1 - ex 10 (data_param)
    if data_param == "zi":
      format = "%A, %-d %B %Y"
    elif data_param == "timp":
      format = "%H:%M:%S"
    format = format.replace("%A", zile_saptamana[data_curenta.weekday()])
    format = format.replace("%B", luni_an[data_curenta.month - 1])
    #return data_curenta.strftime(format)
    return f"""
      <section>
        <p1> Data si ora: {data_curenta.strftime(format)} </p1>
      </section>
    """
  #Lab 1 - ex 9
  def __str__(self):
    return f"id: {self.id} \n ip_client: {self.ip_client} \n url: {self.url()} \n pagina: {self.pagina()} \n data: {self.data()} \n lista_parametri: {self.lista_parametri()}"

#Lab 2 - Task 1 - ex 1
def log(request):
  #Lab 2 - Task 2 - ex 7
  html = ""
  # html = """
  #   <html>
  #     <head>
  #       <title> Log </title>
  #     </head>
  #     <body>
  #       <h1> Informatii despre accesari </h1>
  # """
  ultimele = request.GET.get("ultimele")
  #Lab 2 - Task 1 - ex 2
  accesari_param = request.GET.get("accesari")
  iduri_param = request.GET.getlist("iduri")
  dubluri = (request.GET.get("dubluri", "false").lower())
  #Lab 2 - Task 1 - ex 4
  tabel_param = request.GET.get("tabel")

  accesarile = lista_accesari
  eroare = ""

  if accesari_param == "nr":
    html += f"""
      <section>
        <h2>Numar accesari</h2>
        <p>Numarul total de accesari din sesiunea curenta este: {len(lista_accesari)}</p>
      </section>
    """
  #Lab 2 - Task 1 - ex 3
  elif accesari_param == "detalii":
    html += """
      <section>
        <h2>Detalii accesari</h2>
        <ul>
    """
    for accesare in lista_accesari:
        html += f"""
          <li>{accesare.data()}</li>
        """
    html += """
            </ul>
        </section>
    """

  if iduri_param:
    lista_iduri = []
    for grup_iduri in iduri_param:
      iduri_string = grup_iduri.split(",")
      for id_string in iduri_string:
        id_string = id_string.strip()
        if id_string.isdigit():
          id_int = int(id_string)
          if dubluri == 'true':
            lista_iduri.append(id_int)
          elif id_int not in lista_iduri:
            lista_iduri.append(id_int)
    accesarile = []
    for id in lista_iduri:
      for accesare in lista_accesari:
        if accesare.id == id:
          accesarile.append(accesare)
          break
  elif ultimele is not None:
    try:
        n = int(ultimele)
    except ValueError:
      #Lab 2 - Task 2 - ex 7
      return render(request, "genti/log.html",
        {
          "continut_log":
            "<p style='color: red;'>"
            "Parametrul ultimele trebuie sa fie un numar intreg!"
            "</p>"
        }
      )
      # return HttpResponse("<p1 style='color: red;'>"
      #   "Parametrul ultimele trebuie sa fie un numar intreg!"
      # "</p1>")
    if n <= 0:
      #Lab 2 - Task 2 - ex 7
      return render(request, "genti/log.html",
        {
          "continut_log":
            "<p style='color: red;'>"
            "Parametrul ultimele trebuie sa fie mai mare decat 0!"
            "</p>"
        }
      )
      # return HttpResponse("<p2 style='color: red;'>"
      #   "Parametrul ultimele trebuie sa fie mai mare decat 0!"
      # "</p2>")
    elif n > len(lista_accesari):
      accesarile = lista_accesari
      eroare = ("<p3 style='color: red;'>"
        f"Exista doar {len(lista_accesari)} accesari fata de {n} accesari cerute."
      "</p3>")
    else:
      accesarile = lista_accesari[-n:]

  #Lab 2 - Task 1 - ex 4
  if tabel_param:
    if tabel_param.lower() == "tot":
      coloane = ["id", "ip_client", "url", "pagina", "parametri", "data",]
    else:
      coloane = []
      for coloana in tabel_param.split(","):
        coloana = coloana.strip()
        if coloana:
          coloane.append(coloana)
    html += """
      <table border="1" cellpadding="5">
        <tr>
    """
    for coloana in coloane:
        html += f"<th>{coloana}</th>"
    html += "</tr>"
    for accesare in accesarile:
      html += "<tr>"
      for coloana in coloane:
        if coloana == "id":
            val = accesare.id
        elif coloana == "ip_client":
            val = accesare.ip_client
        elif coloana == "url":
            val = accesare.url()
        elif coloana == "pagina":
            val = accesare.pagina()
        elif coloana == "parametri":
            val = accesare.lista_parametri()
        elif coloana == "data":
            val = accesare.data()
        else:
            val = "Atributa inexistenta"
        html += f"<td>{val}</td>"
      html += "</tr>"
    html += "</table><br>"
  else:
    for accesare in accesarile:
      html += f"""
        <div>
          <p> <b>Accesare {accesare.id}: </b> </p>
          <p>IP: {accesare.ip_client}</p>
          <p>URL: {accesare.url()}</p>
          <p>Pagina: {accesare.pagina()}</p>
          <p>Parametri: {accesare.lista_parametri()}</p>
          <p>Data accesarii: {accesare.data()}</p>
        </div>
        <br>
      """
  html += eroare
  #Lab 2 - Task 1 - ex 5
  if accesarile:
    cnt_pag = Counter(
      accesare.pagina()
      for accesare in accesarile
    )
    pagina_max = max(cnt_pag, key=cnt_pag.get)
    pagina_min = min(cnt_pag, key=cnt_pag.get)
    html += f"""
      <section>
        <p>Pagina cea mai accesata: {pagina_max}</p>
        <p>Pagina cea mai putin accesata: {pagina_min}</p>
      </section>
    """

  #Lab 2 - Task 1 - ex 3
  nume_parametri = list(request.GET.keys())
  html += f"""
    <section>
      <h3>Parametri</h3>
      <p>Numarul parametrilor primiti este: {len(nume_parametri)} </p>
  """
  if nume_parametri:
    html += "<ul>"
    for nume_parametru in nume_parametri:
      html += f"<li>{nume_parametru}</li>"
    html += "</ul>"
  else:
      html += "<p>Nu exista parametri.</p>"
  html += "</section>"
  #Lab 2 - Task 2 - ex 7
  return render(request, "genti/log.html", {"continut_log": html,})
  # html += """
  #     </body>
  #   </html>
  # """
  # return HttpResponse(html)

#Lab 2 - Task 1 - ex 5
def istoric(request):
  # return HttpResponse( """
  #     <h1>Istoric</h1>
  #     <p>Istoricul magazinului</p>
  #   """
  # )
  #Lab 2 - Task 1 - ex 7
  return render(request, "genti/istoric.html")
def despre(request):
  # return HttpResponse("""
  #     <h1>Despre noi</h1>
  #     <p>Informatii despre magazin</p>
  #   """
  # )
  #Lab 2 - Task 1 - ex 7
  return render(request, "genti/despre.html")

def detalii_accesare(request, id):
  id = int(id)
  for accesare in lista_accesari:
    if accesare.id == id:
      return HttpResponse( f"""
        <html>
          <head>
            <title>Accesarea {id}</title>
          </head>
          <body>
            <h>Informatii despre accesarea {id}</h>
            <p>ID: {accesare.id}</p>
            <p>IP: {accesare.ip_client}</p>
            <p>URL: {accesare.url()}</p>
            <p>Pagina: {accesare.pagina()}</p>
            <p>Parametri: {accesare.lista_parametri()}</p>
            <p>Data: {accesare.data()}</p>
          </body>
        </html>
        """
      )
  return HttpResponse(
    f"<p style='color: red;'>Nu exista accesarea cu ID-ul {id}.</p>"
  )

#Lab 2 - Task 2 - ex 4
def contact(request):
  #Lab 2 - Task 1 - ex 10
  return render(request, "genti/in_lucru.html")
  # #Lab 2 - Task 1 - ex 7
  # return render(request, "genti/contact.html")
  # return HttpResponse("""<h1>Contact</h1>""")
def cos_virtual(request):
  #Lab 2 - Task 1 - ex 10
  return render(request, "genti/in_lucru.html")
  # #Lab 2 - Task 1 - ex 7
  # return render(request, "genti/cos_virtual.html")
  # return HttpResponse("""<h1>Cos virtual</h1>""")
def categorii(request):
  #Lab 2 - Task 1 - ex 7
  return render(request, "genti/categorii.html")
  # return HttpResponse("""<h1>Categorii</h1>""")
def oferte(request):
  #Lab 2 - Task 1 - ex 7
  return render(request, "genti/oferte.html")
  # return HttpResponse("""<h1>Oferte</h1>""")


# Lab 6 - Task - ex 3
def register_view(request):
  if request.method == "POST":
    form = CustomUserCreationForm(request.POST)
    if form.is_valid():
      form.save()
      # Lab 5 - Task 1
      messages.success(request, "Contul a fost creat cu succes!")
      return redirect("index")
    # Lab 5 - Task 1
    else:
      messages.error(request, "Contul nu a putut fi creat. Verificati datele introduse!")
  else:
    form = CustomUserCreationForm()
  return render(request, "genti/inregistrare.html", {"form": form})

# Lab 6 - Task - ex 4
def custom_login_view(request):
  if request.method == "POST":
    form = CustomAuthenticationForm(data=request.POST, request=request)
    if form.is_valid():
      user = form.get_user()
      login(request, user)
      # Lab 6 - Task - ex 5
      salveaza_date_in_sesiune(request, user)
      # Lab 5 - Task 1
      messages.debug(request, "Datele utilizatorului au fost salvate in sesiune.")
      if form.cleaned_data.get("ramane_logat"):
        request.session.set_expiry(24 * 60 * 60)
      else:
        request.session.set_expiry(0)
      # Lab 5 - Task 1
      messages.info(request, f"Te-ai autentificat ca {user.username}.")
      # Lab 6 - Task - ex 5
      return redirect("profil")
    # Lab 5 - Task 1
    else:
      messages.warning(request, "Username-ul sau parola sunt incorecte!")
  else:
    form = CustomAuthenticationForm()
  return render(request, "genti/login.html", {"form": form})

def custom_logout_view(request):
  logout(request)
  # Lab 5 - Task 1
  messages.info(request, "Te-ai delogat din cont.")
  return redirect("index")


# Lab 6 - Task - ex 5
def salveaza_date_in_sesiune(request, utilizator):
  date_utilizator = {
    "username": utilizator.username,
    "email": utilizator.email,
    "nume": utilizator.nume,
    "telefon": utilizator.telefon,
    "tara": utilizator.tara,
    "oras": utilizator.oras,
    "strada": utilizator.strada,
  }
  profil = Profil.objects.filter(utilizator=utilizator).first()
  date_profil = None
  if profil:
    date_profil = {
      "judet": profil.judet,
      "cod_postal": profil.cod_postal,
    }
  request.session["date_utilizator"] = date_utilizator
  request.session["date_profil"] = date_profil

@login_required
def profil_view(request):
  # Lab 5 - Task 1
  date_profil = request.session.get("date_profil")
  if date_profil is None:
    messages.warning(request, "Datele optionale ale profilului nu au fost completate.")
  return render(request, "genti/profil.html", {
      "date_utilizator": request.session.get("date_utilizator"),
      "date_profil": request.session.get("date_profil"),
    },
  )

@login_required
def schimbare_parola_view(request):
  if request.method == "POST":
    form = PasswordChangeForm(request.user, request.POST)
    if form.is_valid():
      utilizator = form.save()
      update_session_auth_hash(request, utilizator)
      # Lab 5 - Task 1
      messages.success(request, "Parola a fost modificata cu succes!")
      return redirect("profil")
    # Lab 5 - Task 1
    else:
      messages.error(request, "Parola nu a putut fi modificata. Verificati datele introduse!")
  else:
    form = PasswordChangeForm(request.user)
  return render(request, "genti/schimbare_parola.html", {"form": form},)

@login_required
def modificare_date_view(request):
  if request.method == "POST":
    form = ActualizareDateForm(request.POST, instance=request.user,)
    if form.is_valid():
      utilizator = form.save()
      salveaza_date_in_sesiune(request, utilizator)
      # Lab 5 - Task 1
      messages.debug(request, "Datele actualizate au fost salvate in sesiunea curenta.")
      return redirect("profil")
  else:
    form = ActualizareDateForm(instance=request.user)
  return render(request, "genti/modificare_date.html", {"form": form},)


# Lab 8 - Task 1
def interzis(request):
  nr_accesari_403 = request.session.get("nr_accesari_403", 0)
  nr_accesari_403 += 1
  request.session["nr_accesari_403"] = nr_accesari_403
  context = {
    "titlu": "",
    "mesaj_personalizat": "Nu este permis accesul la resursa curenta.",
    "nr_accesari_403": nr_accesari_403,
    "n_max_403": settings.N_MAX_403,
  }
  return render(request, "genti/403.html", context, status=403)


# Lab 9 - Task 1
def detalii_produs(request, id):
  produs = get_object_or_404(Produs, id_produs=id)
  return render(request, "genti/detalii_produs.html", {"produs": produs})

def detalii_brand(request, id):
  brand = get_object_or_404(Brand, id_brand=id)
  return render(request, "genti/detalii_brand.html", {"brand": brand})

def detalii_categorie(request, id):
  categorie = get_object_or_404(Categorie, id_categorie=id)
  return render(request, "genti/detalii_categorie.html", {"categorie": categorie})

def detalii_oferta(request, id):
  oferta = get_object_or_404(Oferta, id_oferta=id)
  return render(request, "genti/detalii_oferta.html", {"oferta": oferta})

def detalii_eveniment(request, id):
  eveniment = get_object_or_404(Eveniment, id_eveniment=id)
  return render(request, "genti/detalii_eveniment.html", {"eveniment": eveniment})

































from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from .models import Produs

def afis_produse(request):
    nrPagina = request.GET.get("pagina", 1)
    produse = Produs.objects.all().order_by("id_produs")
    paginator = Paginator(produse, 5)
    mesajEroare = None
    try:
        obPagina = paginator.page(nrPagina)
    except PageNotAnInteger:
        obPagina = paginator.page(1)
    except EmptyPage:
        obPagina = None
        mesajEroare = "Nu mai sunt produse"
    return render(request, "genti/produse.html",
      {
        "pagina": obPagina,
        "eroare": mesajEroare,
      }
    )




from django.contrib import messages

def afisare_mesaje(request):
  messages.debug(request, "mesaj de depanare")
  messages.info(request, "mesaj informativ")
  messages.success(request, "actiune cu succes")
  messages.warning(request, "avertisment")
  messages.error(request, "eroare - tb specificata")
  return render(request, 'genti/mesaje.html')


from django.shortcuts import redirect

def redirectionare_index(request):
  messages.success(request, "Ai fost redirectionat!")
  return redirect('index')




#Curs 7
from django.core.mail import send_mail
#trimite_email()
def trimite_email():
    send_mail(
        subject='Salutare!',
        message='Salut. Ce mai faci?',
        html_message='<h1>Salut</h1><p>Ce mai faci?</p>',
        from_email='dianaalexandrescu991@gmail.com',
        recipient_list=['dianaalexandrescu991@gmail.com'],
        fail_silently=False,
    )
