#Lab 6 - Task - ex 2
#!/bin/zsh

if [ -f fisier.sql ]; then rm fisier.sql; fi

set -a
source .env
set +a

export PGPASSWORD="$DB_PASSWORD"

echo "Realizam procesarea tabelelor"

for t in "genti_brand" "genti_categorie" "genti_produs" "genti_oferta" "genti_eveniment" "genti_lotprodus" "genti_produs_categorii" "genti_oferta_produse" "genti_eveniment_produse"; do
    echo "Tabelul $t"
    pg_dump --column-inserts --data-only --inserts -h localhost -U genti_user -p 2303 -d GENTI -t "$t" >> fisier.sql
done

unset PGPASSWORD