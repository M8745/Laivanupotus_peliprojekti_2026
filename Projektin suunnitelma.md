## **Laivanupotus peliprojektin suunnitelma**



Projektin ideana on tehdä kahden hengen ryhmätyönä laivanupotuspeli. Peli ohjelmoidaan pythonilla ja peliä pelataan komentoriviltä.

Pelissä pelaajan ja tietokonevastustajan laudat arvotaan ensin satunnaisesti, jonka jälkeen pelaaja ja tietokone ampuvat toistensa lautoja vuoroittain.

Voittaja on tietysti se, joka upottaa ensin toisen kaikki laivat.





### **Tavoitteet:**



* Oppia suunnittelemaan ohjelmistoja tiimiprojekteina
* Oppia jakamaan työtehtäviä tiimin jäsenten kesken
* Oppia ohjelmoimaan laajempia ohjelmistokokonaisuuksia tiimityönä
* Oppia rakentamaan ohjelmistoja jakamalla ne eri moduuleihin
* Oppia hyödyntämään ohjelmistoissa erilaisia tiedostotyyppejä





### **Peliin suunnitellut toiminnot:**





* Pelaaja voi lukea pelin ohjeet.
* Asetustiedostosta voi säätää pelilaudan kokoa sekä eri laivojen nimiä, määriä ja pituuksia.
* Ohjelma kysyy pelaajan nimen.
* Ohjelma piirtää pelilaudan grafiikat komentoriville.
* Ohjelma asettelee pelaajan ja tietokonevastustajan laivat satunnaisesti laudalle.
* Pelaaja valitsee koordinaatit syöttämällä mihin tietokonevastustajan ruutuun haluaa ampua.
* Tietokonevastustaja ampuu satunnaista ruutua pelaajan laudalla.
* Peli päättyy, kun pelaajan tai tietokoneen kaikki laivat ovat tuhoutuneet.
* Ohjelma tallentaa pelin tulokset ja pelaaja voi tarkastella niitä.





### **Rakenne:**



Ohjelmiston rakenne koostuu neljästä eri moduulista sekä kolmesta tiedostosta.



#### **Moduulit:**



**lauta.py:**

* Luokka "lauta".
* Pelilaudan muodostaminen ja piirtäminen.
* Laivojen sijoittaminen pelilaudalle satunnaisesti.
* Ampuminen.
* 



**peli.py:**

* Molempien pelilautojen näyttäminen.
* Pelaajan vuoro eli vastustajan lautaan ampuminen.
* Tietokonevastustajan vuoro eli pelaajan lautaan ampuminen.
* Pelin kaikkien vaiheiden pyöritys.



**main.py:**

* Valikko.
* Pelaajan tietojen kysyminen.
* Tulosten ja ohjeiden näyttäminen.
* Pelaamisen aloittaminen.



**tiedostot.py:**

* Asetusten, ohjeiden ja tulosten lukeminen.
* Tulosten tallennus.



#### **Tiedostot:**



**asetukset.json:**

* Laudan koko sekä laivojen nimet, lukumäärät ja pituudet.
* Asetusarvojen muuttaminen.



**ohjeet.txt:**

* Pelin ohjeet tekstitiedostona.



**tulokset.csv:**

* Pelattujen pelien tulokset, joita pelaaja voi katsoa valikon kautta.
* Syntyy automaattisesti ensimmäisen pelin jälkeen.





### **Työjako:**



**Yhteiset:** Suunnitelma, loppuraportti ja ohjelman lopullinen testaus.



**Mikael:** Lauta ja peli -moduulit.



**Henrik:** Asetus-, ohje- ja tulostiedostot sekä main -moduuli.





### **Työjärjestys:**



1\. Suunnitelman tekeminen

2\. Asetus- ja ohjetiedostot, tiedostojen käsittely sekä muusta koodista riippumattoman koodin kirjoitus

3\. Pelin kulku ja valikko

4\. Viimeistely ja testaaminen

5\. Loppuraportti ja palautus

