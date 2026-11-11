--
-- PostgreSQL database dump
--

\restrict 52s6OptSbUr4tlBJ1NN52kzaPdJS7As5hg4JvmGY4hoowSYwWIZL8ehiHz9Yv6D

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
-- Data for Name: genti_produs; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (1, 'genti1', 'rosu', 'piele', 'feminin', 100.00, '2026-10-22');
INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (2, 'genti2', 'albastru', 'piele', 'masculin', 120.00, '2026-10-22');
INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (3, 'genti3', 'galben', 'poliester', 'feminin', 100.00, '2026-10-22');
INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (4, 'genti4', 'galben', 'piele', 'feminin', 100.00, '2026-10-22');
INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (5, 'genti5', 'negru', 'piele ecologica', 'feminin', 100.00, '2026-10-22');
INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (6, 'genti6', 'alb', 'piele ecologica', 'masculin', 300.00, '2026-10-22');
INSERT INTO public.genti_produs (id, descriere, culoare, material, sex, pret, data_adaugare) VALUES (7, 'genti7', 'alb', 'piele ecologica', 'masculin', 520.00, '2026-10-22');


--
-- Name: genti_produs_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.genti_produs_id_seq', 7, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 52s6OptSbUr4tlBJ1NN52kzaPdJS7As5hg4JvmGY4hoowSYwWIZL8ehiHz9Yv6D

