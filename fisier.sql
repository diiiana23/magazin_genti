--
-- PostgreSQL database dump
--

\restrict BxVX0xXdiwY3pWlrqPLU2auKd7gUksVFH4842oZTQwvcUPjEgYIxFK8wvAkjVEE

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_brand; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_brand (id_brand, nume, descriere, site_oficial, email_contact) VALUES (1, 'Furla', 'Brand italian de lux cunoscut pentru genti si accesorii din piele.', 'https://www.furla.com', 'customerservice@furla.com');
INSERT INTO public.genti_brand (id_brand, nume, descriere, site_oficial, email_contact) VALUES (2, 'Longchamp', 'Brand francez producator de genti, articole din piele si accesorii.', 'https://www.longchamp.com', 'service.clientele@longchamp.com');
INSERT INTO public.genti_brand (id_brand, nume, descriere, site_oficial, email_contact) VALUES (3, 'Michael Kors', 'Brand international de moda care produce genti, accesorii si articole vestimentare.', 'https://www.michaelkors.eu', 'europe.customerservice@michaelkors.com');
INSERT INTO public.genti_brand (id_brand, nume, descriere, site_oficial, email_contact) VALUES (4, 'Prada', 'Brand italian de lux producator de genti, articole din piele si accesorii.', 'https://www.prada.com', 'client.service.eu@prada.com');
INSERT INTO public.genti_brand (id_brand, nume, descriere, site_oficial, email_contact) VALUES (5, 'Samsonite', 'Brand international specializat in bagaje, genti de voiaj si rucsacuri.', 'https://www.samsonite.ro', 'contact@gbsystem.ro');


--
-- Name: genti_brand_id_brand_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_brand_id_brand_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict BxVX0xXdiwY3pWlrqPLU2auKd7gUksVFH4842oZTQwvcUPjEgYIxFK8wvAkjVEE

--
-- PostgreSQL database dump
--

\restrict 02xwmvEFJ0wwqNJVWHDOamZKIC6j13sAg9Ln00ZUPLIgZP40TkbAUgSuGjjEdH9

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_categorie; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_categorie (id_categorie, nume, descriere, sigla, culoare, este_activa) VALUES (1, 'Genti de mana', 'Genti elegante si practice, potrivite pentru utilizarea zilnica.', 'categorii/11.png', '#C8A27C', true);
INSERT INTO public.genti_categorie (id_categorie, nume, descriere, sigla, culoare, este_activa) VALUES (3, 'Genti de umar', 'Genti cu bareta, potrivite pentru tinute casual sau elegante.', 'categorii/3.png', '#8B5E3C', true);
INSERT INTO public.genti_categorie (id_categorie, nume, descriere, sigla, culoare, este_activa) VALUES (2, 'Rucsacuri', 'Rucsacuri moderne si confortabile pentru activitati zilnice si calatorii.', 'categorii/2.png', '#3D405B', true);
INSERT INTO public.genti_categorie (id_categorie, nume, descriere, sigla, culoare, este_activa) VALUES (4, 'Genti de voiaj', 'Genti spatioase, concepute pentru calatorii si transportarea bagajelor.', 'categorii/44.jpg', '#355070', true);
INSERT INTO public.genti_categorie (id_categorie, nume, descriere, sigla, culoare, este_activa) VALUES (5, 'Clutch-uri', 'Genti de dimensiuni reduse, potrivite pentru evenimente si tinute de seara.', 'categorii/5.jpg', '#D4AF37', true);


--
-- Name: genti_categorie_id_categorie_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_categorie_id_categorie_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 02xwmvEFJ0wwqNJVWHDOamZKIC6j13sAg9Ln00ZUPLIgZP40TkbAUgSuGjjEdH9

--
-- PostgreSQL database dump
--

\restrict AE9rUo9vOQXDE3w0QOVoRDYM0UHrd2c8LfO0NVlxPq8YjP5Uusb4lftsyuNPrSN

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_produs; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (1, 'produse/29beb82fed6c44179644b6f99e6657a7.jpg.webp', 'Furla 1927 Top Handle Mini, geanta eleganta de mana cu bareta detasabila.', 'Negru', 'Piele naturala texturata', 'feminin', 2450.00, '2026-11-11 21:56:34.884941+02', 1);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (2, 'produse/2.webp', 'Furla Goccia Shoulder Bag, geanta de umar cu design curbat si inchidere metalica.', 'Bej', 'Piele naturala', 'feminin', 1890.00, '2026-11-11 21:57:33.7834+02', 1);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (3, 'produse/3.webp', 'Longchamp Le Pliage Original L, geanta pliabila usoara si spatioasa.', 'Bleumarin', 'Panza reciclata si piele', 'unisex', 790.00, '2026-11-11 21:58:36.535821+02', 2);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (4, 'produse/4.webp', 'Longchamp Le Pliage Original Backpack, rucsac pliabil pentru utilizare zilnica.', 'Negru', 'Panza reciclata si piele', 'unisex', 950.00, '2026-11-11 21:59:37.713806+02', 2);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (5, 'produse/5.webp', 'Michael Kors Jet Set Travel, geanta de umar spatioasa cu detalii aurii.', 'Maro', 'Panza acoperita si piele', 'feminin', 1450.00, '2026-11-11 22:00:31.020508+02', 3);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (6, 'produse/6.avif', 'Michael Kors Marilyn Medium Satchel, geanta structurata cu bareta detasabila.', 'Crem', 'Piele naturala', 'feminin', 1750.00, '2026-11-11 22:01:35.730646+02', 3);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (7, 'produse/7.avif', 'Prada Re-Edition 2005, geanta de umar inspirata de modelul emblematic din anul 2005.', 'Negru', 'Re-Nylon si piele Saffiano', 'feminin', 6950.00, '2026-11-11 22:02:31.805074+02', 4);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (8, 'produse/8.webp', 'Prada Galleria Saffiano, geanta de mana structurata cu finisaje elegante.', 'Rosu', 'Piele Saffiano', 'feminin', 19500.00, '2026-11-11 22:03:28.790575+02', 4);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (9, 'produse/9.webp', 'Samsonite Pro-DLX 6, rucsac profesional cu compartiment pentru laptop.', 'Negru', 'Nailon balistic si poliuretan', 'unisex', 1450.00, '2026-11-11 22:04:59.922126+02', 5);
INSERT INTO public.genti_produs (id_produs, imagini, descriere, culoare, material, sex, pret, data_adaugare, brand_id) VALUES (10, 'produse/10.webp', 'Samsonite Ecodiver Duffle, geanta rezistenta si spatioasa pentru calatorii.', 'Galben', 'Poliester reciclat', 'unisex', 850.00, '2026-11-11 22:06:05.017914+02', 5);


--
-- Name: genti_produs_id_produs_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_produs_id_produs_seq', 10, true);


--
-- PostgreSQL database dump complete
--

\unrestrict AE9rUo9vOQXDE3w0QOVoRDYM0UHrd2c8LfO0NVlxPq8YjP5Uusb4lftsyuNPrSN

--
-- PostgreSQL database dump
--

\restrict GQa0ktPbMQ1f5uxsdk4d90YxfqSEesIaoNTKz2dlGD7UZ00w3MXo6TLz5NdeKDu

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_oferta; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_oferta (id_oferta, tip, descriere, discount, data_inceput, data_final) VALUES (1, 'procentuala', 'Reducere speciala pentru gentile Furla.', 15.00, '2026-11-30', '2027-03-17');
INSERT INTO public.genti_oferta (id_oferta, tip, descriere, discount, data_inceput, data_final) VALUES (2, 'procentuala', 'Oferta pentru produsele Longchamp din colectia Le Pliage.', 10.00, '2026-11-26', '2027-02-05');
INSERT INTO public.genti_oferta (id_oferta, tip, descriere, discount, data_inceput, data_final) VALUES (3, 'procentuala', 'Reducere Black Friday pentru o selectie de genti si rucsacuri.', 25.00, '2026-11-26', '2027-04-07');
INSERT INTO public.genti_oferta (id_oferta, tip, descriere, discount, data_inceput, data_final) VALUES (4, 'procentuala', 'Oferta speciala pentru gentile Prada selectate.', 12.00, '2026-11-30', '2027-02-17');
INSERT INTO public.genti_oferta (id_oferta, tip, descriere, discount, data_inceput, data_final) VALUES (5, 'procentuala', 'Reducere de sarbatori pentru produse selectate din toate brandurile.', 20.00, '2026-11-26', '2027-02-07');


--
-- Name: genti_oferta_id_oferta_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_oferta_id_oferta_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict GQa0ktPbMQ1f5uxsdk4d90YxfqSEesIaoNTKz2dlGD7UZ00w3MXo6TLz5NdeKDu

--
-- PostgreSQL database dump
--

\restrict a9z6ev4YqFgiwFn0eaGQnJfdbOgZc0qh9DLWPEf4gBcrDJpU2bDXgkXM2uGVHuO

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_eveniment; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_eveniment (id_eveniment, nume, descriere, data_incepere, data_final) VALUES (1, 'Lansare colectie de iarna', 'Prezentarea noii colectii de genti si accesorii pentru sezonul de iarna.', '2026-11-11', '2027-01-19');
INSERT INTO public.genti_eveniment (id_eveniment, nume, descriere, data_incepere, data_final) VALUES (2, 'Black Friday Veloura', 'Eveniment promotional cu reduceri pentru o selectie de produse.', '2026-12-30', '2027-01-30');
INSERT INTO public.genti_eveniment (id_eveniment, nume, descriere, data_incepere, data_final) VALUES (3, 'Saptamana gentilor de voiaj', 'Eveniment dedicat gentilor si rucsacurilor potrivite pentru calatorii.', '2027-02-10', '2027-03-17');
INSERT INTO public.genti_eveniment (id_eveniment, nume, descriere, data_incepere, data_final) VALUES (4, 'Ziua brandurilor italiene', 'Prezentarea produselor realizate de brandurile italiene Furla si Prada.', '2027-02-08', '2027-05-04');
INSERT INTO public.genti_eveniment (id_eveniment, nume, descriere, data_incepere, data_final) VALUES (5, 'Targ de cadouri de Craciun', 'Selectie speciala de genti potrivite pentru cadourile de sarbatori.', '2026-12-09', '2027-02-10');


--
-- Name: genti_eveniment_id_eveniment_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_eveniment_id_eveniment_seq', 5, true);


--
-- PostgreSQL database dump complete
--

\unrestrict a9z6ev4YqFgiwFn0eaGQnJfdbOgZc0qh9DLWPEf4gBcrDJpU2bDXgkXM2uGVHuO

--
-- PostgreSQL database dump
--

\restrict GtMLc3q3W11N89SC0NwNm1nzfUd0wvqezPpcdd1pWvtbmWGMmmZzHjR1I2fLYp1

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_lotprodus; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (1, 12, 1700.00, '2026-11-30', 1);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (2, 15, 1250.00, '2026-11-11', 2);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (3, 25, 520.00, '2026-11-11', 3);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (4, 18, 650.00, '2026-11-11', 4);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (5, 10, 980.00, '2026-11-11', 5);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (6, 8, 1200.00, '2026-11-11', 6);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (7, 6, 4400.00, '2026-11-11', 7);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (8, 5, 9500.00, '2026-11-11', 8);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (9, 20, 950.00, '2026-11-11', 9);
INSERT INTO public.genti_lotprodus (id_lot, cantitate, cost, data_intrare, produs_id) VALUES (10, 22, 580.00, '2026-11-11', 10);


--
-- Name: genti_lotprodus_id_lot_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_lotprodus_id_lot_seq', 10, true);


--
-- PostgreSQL database dump complete
--

\unrestrict GtMLc3q3W11N89SC0NwNm1nzfUd0wvqezPpcdd1pWvtbmWGMmmZzHjR1I2fLYp1

--
-- PostgreSQL database dump
--

\restrict YaahXxpPGC5Ugaryo3vr6APgKbfuVkohstdsI0VFx2Tvd93heh4uLQLsghyiik0

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_produs_categorii; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (1, 1, 1);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (2, 1, 3);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (3, 2, 3);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (4, 3, 1);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (5, 3, 4);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (6, 4, 2);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (7, 5, 3);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (8, 6, 1);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (9, 6, 3);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (10, 7, 3);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (11, 8, 1);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (12, 9, 2);
INSERT INTO public.genti_produs_categorii (id, produs_id, categorie_id) VALUES (13, 10, 4);


--
-- Name: genti_produs_categorii_id_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_produs_categorii_id_seq', 13, true);


--
-- PostgreSQL database dump complete
--

\unrestrict YaahXxpPGC5Ugaryo3vr6APgKbfuVkohstdsI0VFx2Tvd93heh4uLQLsghyiik0

--
-- PostgreSQL database dump
--

\restrict 9QUx5bkMppLMKUJQLDiIwtS24H31XQkvjSpaorSUYGe0lyCX9QCCuuPEe2SQfeK

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_oferta_produse; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (1, 1, 1);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (2, 1, 2);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (3, 2, 3);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (4, 2, 4);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (5, 3, 9);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (6, 3, 10);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (7, 3, 5);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (8, 3, 6);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (9, 4, 8);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (10, 4, 7);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (11, 5, 1);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (12, 5, 3);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (13, 5, 6);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (14, 5, 7);
INSERT INTO public.genti_oferta_produse (id, oferta_id, produs_id) VALUES (15, 5, 10);


--
-- Name: genti_oferta_produse_id_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_oferta_produse_id_seq', 15, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 9QUx5bkMppLMKUJQLDiIwtS24H31XQkvjSpaorSUYGe0lyCX9QCCuuPEe2SQfeK

--
-- PostgreSQL database dump
--

\restrict XcbB9d0La9I4sJuvHYz4ZD9p9xM9uvcOWEAEp2bTHdcDJEsbX9DvwMo9ImVEIum

-- Dumped from database version 18.0
-- Dumped by pg_dump version 18.1 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: genti_eveniment_produse; Type: TABLE DATA; Schema: public; Owner: genti_user
--

INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (1, 1, 8);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (2, 1, 1);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (3, 1, 2);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (4, 2, 9);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (5, 2, 10);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (6, 2, 3);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (7, 2, 5);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (8, 3, 9);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (9, 3, 10);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (10, 3, 3);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (11, 3, 4);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (12, 4, 8);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (13, 4, 1);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (14, 4, 2);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (15, 4, 7);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (16, 5, 1);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (17, 5, 4);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (18, 5, 6);
INSERT INTO public.genti_eveniment_produse (id, eveniment_id, produs_id) VALUES (19, 5, 7);


--
-- Name: genti_eveniment_produse_id_seq; Type: SEQUENCE SET; Schema: public; Owner: genti_user
--

SELECT pg_catalog.setval('public.genti_eveniment_produse_id_seq', 19, true);


--
-- PostgreSQL database dump complete
--

\unrestrict XcbB9d0La9I4sJuvHYz4ZD9p9xM9uvcOWEAEp2bTHdcDJEsbX9DvwMo9ImVEIum

