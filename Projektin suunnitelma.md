### **Laivanupotus peliprojektin suunnitelma**



Projektin ideana on tehdä kahden hengen ryhmätyönä laivanupotuspeli. Peli ohjelmoidaan pythonilla ja peliä pelataan komentoriviltä.

Pelissä pelaaja ja tietokonevastustaja ampuvat toistensa lautoja vuoroittain, ja voittaja on se, joka upottaa ensin toisen kaikki laivat.





##### **Tavoitteet:**



* Oppia suunnittelemaan ohjelmistoja tiimiprojekteina
* Oppia jakamaan työtehtäviä tiimin jäsenten kesken
* Oppia ohjelmoimaan laajempia ohjelmistokokonaisuuksia tiimissä
* Oppia rakentamaan ohjelmistoja jakamalla ne eri moduuleihin
* Oppia hyödyntämään ohjelmistoissa erilaisia tiedostotyyppejä





##### **Peliin suunnitellut toiminnot:**



* Ohjelma piirtää pelilaudan grafiikat komentoriville
* Asetustiedostosta voi säätää pelilaudan kokoa sekä eri laivojen määriä ja pituuksia
* Ohjelma kysyy pelaajan nimen
* Ohjelma asettelee pelaajan ja tietokonevastustajan laivat satunnaisesti laudalle
* Pelaaja valitsee kordinaatit syöttämällä mihin haluaa ampua
* Tietokonevastustaja ampuu satunnaista ruutua pelaajan laudalla
* Ohjelma tallentaa pelin tulokset ja pelaaja voi tarkastella niitä





##### **Rakenne:** 



Ohjelmiston rakenne koostuu neljästä eri moduulista sekä kolmesta tiedostosta.



###### **Moduulit:**



**lauta.py:** 

* Luokka "lauta"
* Pelilaudan muodostaminen ja piirtäminen
* Laivojen sijoittaminen pelilaudalle



**peli.py:** 

* Pelaajan vuoro eli vastujan lautaan ampuminen
* Tietokonevastustajan vuoro eli pelaajan lautaan ampuminen



**main.py:** 

* Valikko
* Pelaajan tietojen kysyminen
* Tulosten ja ohjeiden näyttäminen



**tiedostot.py:** 

* asetusten, ohjeiden ja tulosten lukeminen sekä tallennus



###### **Tiedostot:**



**asetukset.json:** 

* Laudan koko sekä laivojen nimet, lukumäärät ja pituudet
* Asetusarvojen muuttaminen



**ohjeet.txt:** 

* Pelin ohjeet tekstitiedostona



**tulokset.csv:** 

* Pelattujen pelien tulokset, joita pelaaja voi katsoa valikon kautta
* Syntyy automaattisesti ensimmäisen pelin jälkeen





##### **Työjärjestys:**



1\. Suunnitelma

2\. Asetus- ja ohjetiedostot

3\. Muusta koodista riippumattoman koodin kirjoitus

4\. Tiedostojen käsittely

5\. Pelin kulku ja valikko

6\. Viimeistely ja testaaminen

7\. Loppuraportti ja palautus





