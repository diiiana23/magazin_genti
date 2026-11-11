from .views import Accesare, lista_accesari

#Lab 1 - ex 8
class MiddlewareIP:
  def __init__(self, get_response):
    self.get_response = get_response
  def __call__(self, request):
    string_ip = request.META.get('HTTP_X_FORWARDED_FOR')
    if string_ip:
      ip = string_ip.split(',')[-1].strip()
    else:
      ip = request.META.get('REMOTE_ADDR')
      
    request.ip = ip   #adaug o proprietate noua pt request, anume ip
    #Lab 1 - ex 4
    request.accesare = Accesare(
      request.ip,
      request.build_absolute_uri(),
      request.GET.dict(),
    )
    print(request.accesare)
    #Lab 2 - Task 1 - ex 1
    lista_accesari.append(request.accesare)
    
    response = self.get_response(request)
    return response