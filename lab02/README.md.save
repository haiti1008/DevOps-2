# Lab 2 — URI en resource bouwen (RESTCONF)

**Student:** Haitham
**Vak:** DevNet Network Automation
**Module 1:** YANG en Model-Driven Programmability

## Doel

Uit een host, de RESTCONF-root en een resource een RESTCONF-URI opbouwen en die afdrukken. Daarna testen of de URI werkt op een labdevice (CSR1000v).

## Bestanden

| Bestand | Inhoud |
|---|---|
| `lab02_uri.py` | Python-script dat de URI opbouwt en afdrukt |
| `screenshots/` | Screenshots van de output en de curl-test |
| `README.md` | Verklaring, foutanalyse en reflectie |

## Uitvoeren

```bash
python3 lab02_uri.py
```

Output:

```
Host          : 192.168.56.101
RESTCONF root : restconf
Resource      : ietf-interfaces:interfaces
Volledige URI : https://192.168.56.101/restconf/data/ietf-interfaces:interfaces
```

## Verklaring van de werking

Een RESTCONF-URI heeft altijd dezelfde opbouw:

```
https://<host>/<restconf-root>/data/<module>:<resource>
```

| Onderdeel | Waarde in dit lab | Betekenis |
|---|---|---|
| host | `192.168.56.101` | IP-adres van de CSR1000v |
| restconf-root | `restconf` | Standaardpad waar de RESTCONF-service op het device luistert |
| `data` | vast | Verwijst naar de data-datastore (configuratie en operationele data) |
| module:resource | `ietf-interfaces:interfaces` | YANG-module `ietf-interfaces`, daarin de container `interfaces` |

In het script worden host, root, module en resource eerst in aparte variabelen opgeslagen. Met een f-string worden ze samengevoegd tot `module:resource` en daarna tot de volledige URI. In dit script gebeurt dat enkel met strings: er is nog geen netwerkverkeer.

De dubbele punt tussen module en resource is de YANG-notatie: links de modulenaam, rechts het element uit die module.

## Test op het labdevice

De URI is getest met `curl` (de `-k` optie negeert het self-signed certificaat, uitsluitend toegestaan in het geïsoleerde lab):

```bash
curl -k -u '<gebruiker>:<wachtwoord>' \
  -H "Accept: application/yang-data+json" \
  https://192.168.56.101/restconf/data/ietf-interfaces:interfaces
```

Het device antwoordde met JSON die begint met `ietf-interfaces:interfaces` en de interface `GigabitEthernet1` bevat. Daaruit blijkt dat de URI correct is, RESTCONF actief is en de login werkt. De credentials staan bewust niet in de broncode of in deze README.

## Foutanalyse

**1. Connection refused (curl error 7)**
Eerste test op `10.10.20.48` (adres van de DevNet-sandbox) mislukte met `Failed to connect ... port 443: Connection refused`. De ping naar dat adres gaf 100% packet loss. De URI zelf was dus niet fout: het adres hoorde niet bij mijn eigen labdevice. Oplossing: het IP van de eigen CSR1000v opzoeken (`192.168.56.101`), de ping testen (0% loss) en `host` in het script aanpassen.

**2. Router-commando's in de Linux-terminal**
`show ip interface brief` gaf `Command 'show' not found`. Dat zijn router-commando's, die moet je in de console van de CSR1000v typen en niet in de terminal van de DevAsc VM.

**3. Linux-syntax op de router**
`ping -c 3 ...` gaf `Invalid input detected at '^' marker` op de router. De optie `-c` bestaat enkel in Linux. Op een Cisco-router typ je `ping <ip>`.

**4. `Bad return value` in het RESTCONF-antwoord**
Het antwoord bevat een `errors`-blok met `Bad return value` bij het pad `/ietf-interfaces:interfaces/interface=GigabitEthernet1/ietf-ip:ipv6/address`. Dit is een probleem aan de kant van het device: het IPv6-gedeelte van GigabitEthernet1 (beschrijving "IPv6 ADDRESS FROM ANSIBLE", waarschijnlijk uit een eerdere configuratie) kon niet netjes worden teruggegeven. Het heeft geen invloed op de URI. Een specifieker pad zoals `.../interface=GigabitEthernet1/name` vermijdt dit deel.

## Reflectie

**Welke data gaat erin?**
Host, RESTCONF-root, modulenaam en resourcenaam. Bij de test met curl komen daar de login en de `Accept`-header bij.

**Welke bewerking gebeurt er?**
In het script is dat string-samenstelling met een f-string. Bij de test is het een HTTP GET-aanvraag op de URI.

**Wat komt eruit?**
Een volledige RESTCONF-URI, en bij de GET-aanvraag JSON-data van de interfaces volgens het YANG-model `ietf-interfaces`.

**Hoe controleer je dat het resultaat correct is?**
Door de URI te vergelijken met het patroon `https://<host>/<root>/data/<module>:<resource>` en door de GET-aanvraag uit te voeren. JSON terug betekent dat de URI klopt. Een 404 zou wijzen op een foute URI, een 401 op foute credentials en een timeout of connection refused op een onbereikbaar device of een service die niet actief is.

**Wat ik geleerd heb**
Het verschil tussen de Linux-terminal en de router-CLI, dat een foutmelding vaak over de bestemming gaat en niet over de code, en dat YANG de structuur van de data bepaalt die je via RESTCONF opvraagt.
