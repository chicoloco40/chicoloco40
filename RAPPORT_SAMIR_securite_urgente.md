# URGENT SECURITY REPORT — FOR SAMIR LIBARI (CHICO LOCO 40)

*Prepared by Tether for Marouan — December 26, 2026. English first, French below.*

---

## 1. What is happening to you

You are the target of an organized online fraud. They are not "Fidelity." They are not your friends. They built a fake world to take over your computer.

**The trick works in 3 steps:**

1. **Trust:** You receive "Fidelity Digital Assets" news emails from `hello@fidelitydigitalassetsnews.press`. This is NOT Fidelity. Fidelity's only website is `fidelity.com`. The `.press` domain is a fake, registered through Squarespace with hidden ownership, sent from Amazon servers. It exists only to make you trust the name "Fidelity."
2. **The bait:** Files with names like `Fidelity_Tax_update.bat` and `Pantera_Transcript-Docusign.bat` — found ON YOUR USB STICK. They look like tax or document files. They are not. When opened, each one silently installs a remote-control program called **ScreenConnect** (hidden as "SC_FeedbackTool.msi"). It bypasses Windows security warnings and shows a fake "Installation completed" message.
3. **Control:** Once installed, the attacker connects to your computer from their server and can see your screen, read your files, take your passwords, and control everything — from anywhere in the world.

**Their server (confirmed):**
- Control portal: `expentriallysenorita.com` — registered September 1, 2026, through CNOBIN (a cheap Chinese registrar that hides ownership). Serves a ScreenConnect login page (software version 25.3.4).
- Backup domain: `tergen34sercemer.com` — registered October 27, 2026, through NICENIC (same kind of registrar). Same server.
- The machine: `64.224.17.37` — a Windows server at Swerve Sites (Utah, USA). Certificate created December 22, 2026 — they activated this operation **four days ago**.
- The fake newsletter is sent from Amazon servers (44.226.226.6) via a Porkbun email service.

**Who they are:** a fraud ring using throwaway Gmail handles. In your own Gmail blocklist we found the kind of accounts they use: `adenijiquadri198@gmail.com`, `angelagracy92@gmail.com`, `pablochase41909@gmail.com`, `semilyrowe@gmail.com`, `oranusshamza@techcartel.space` and others. These are burner identities, rotated constantly. They registered their domains in China precisely so nobody can find them. We are still working to identify them — do not trust anyone who contacts you claiming to "help recover" anything; that is the same fraud in a second costume.

**You are the victim, Samir. Not the attacker. Your USB stick carried their weapons because they gave them to you.**

---

## 2. Do this RIGHT NOW — in order

**Step 1 — Disconnect.** If any of your computers feels like it moves on its own, or if someone you don't know ever "helped" you over the phone or by remote access: unplug the internet cable / turn off Wi-Fi on that machine immediately.

**Step 2 — Check if the remote-control program is installed.**
- Press `Windows + R`, type `services.msc`, press Enter.
- Look for any service whose name starts with **"ScreenConnect"** or "ConnectWise".
- If you find one: right-click → **Stop**. Then delete the folder `C:\Program Files (x86)\ScreenConnect Client` (or `C:\Program Files\ScreenConnect Client`).
- Also look in `C:\Users\<you>\AppData\Local\Temp` for files named `SC_FeedbackTool*` — delete them.

**Step 3 — Scan everything.**
- Windows Security → Virus & threat protection → **Full scan**. Let it finish.
- If you can, install Malwarebytes and run it too (from an official source only).

**Step 4 — Change your passwords — from a CLEAN device** (a phone you trust, not the possibly-infected PC), starting with:
1. **Gmail (`samuux.loco@gmail.com`)** — first, because everything else resets through it. Then turn on **2-Step Verification**.
2. Inside Gmail check: **Settings → Filters and Blocked Addresses** (remove unknown forwarding rules) and **Settings → Forwarding and POP/IMAP** (make sure no email is being forwarded to an address you don't know — scammers do this to keep access after you change the password).
3. Then: PayPal, Payoneer/Juno, Spotify, GitHub, Apple, and your social accounts.

**Step 5 — Your leaked keys.** Your USB stick (the one that circulates) contains: your Juno bank API keys, a Postman vault key, GitHub recovery codes, Element keys and a private key file (`cl40-world.2026-08-03.private-key.pem`). Treat all of them as **stolen**: rotate/regenerate them in each service, delete the files from the stick.

**Step 6 — Stop the bleeding.**
- **Never** open `.bat`, `.cmd`, `.exe`, `.scr` files that arrive by email, WhatsApp or download — no matter the name ("tax update", "Docusign", "invoice", "transcript").
- **Never** trust any email about "Fidelity" unless it comes from `@fidelity.com`.
- Block and delete `hello@fidelitydigitalassetsnews.press`. Report it to Google as phishing.
- Do not pay anyone who says they can "recover your money" or "fix your computer." That is the same scam, round two.

**Step 7 — The USB stick: store it, do not plug it anywhere.** It still carries weaponized files. Do not plug it into any computer, yours or anyone else's — that is how the infection travels. Your music, images and documents on it are not lost: files can be recovered safely later without opening the dangerous ones. Until then: keep the stick in a drawer, unplugged.

**Note on formatting your laptop:** formatting is the right and fastest cure — it removes the remote-control program completely. But remember: the attackers may already have read your files and taken passwords BEFORE you format. So even after formatting, Steps 4 and 5 (change passwords, rotate the leaked keys, check Gmail forwarding) are NOT optional — do them from a clean device.

---

## 3. What is being done about the attackers

Marouan's team is actively working on the attackers' infrastructure (the ScreenConnect portal and the server behind it) to identify them and stop the operation. This report will be updated when we have more.

*If anything on a computer of yours was remote-controlled, assume its files were read. Change the passwords first, scan second, and never re-use the old ones.*

---

---

# RAPPORT DE SÉCURITÉ URGENT — POUR SAMIR LIBARI (CHICO LOCO 40)

*Préparé par Tether pour Marouan — 26 décembre 2026. Anglais ci-dessus, français ci-dessous.*

## 1. Ce qui t'arrive

Tu es la cible d'une fraude organisée. Ces gens ne sont PAS Fidelity. Ce ne sont pas tes amis. Ils ont construit un faux monde pour prendre le contrôle de ton ordinateur.

**L'arnaque en 3 étapes :**

1. **La confiance :** tu reçois des emails « Fidelity Digital Assets » de `hello@fidelitydigitalassetsnews.press`. Ce n'est PAS Fidelity — le seul vrai site de Fidelity est `fidelity.com`. Le domaine `.press` est faux, enregistré via Squarespace avec identité cachée, envoyé depuis des serveurs Amazon. Il n'existe que pour te faire croire au nom « Fidelity ».
2. **L'appât :** des fichiers nommés `Fidelity_Tax_update.bat` et `Pantera_Transcript-Docusign.bat` — retrouvés SUR TA CLÉ USB. Ils ressemblent à des documents. Ils n'en sont pas. À l'ouverture, chacun installe en silence un programme de contrôle à distance appelé **ScreenConnect** (caché sous le nom « SC_FeedbackTool.msi »). Il contourne les alertes de sécurité de Windows et affiche un faux message « Installation terminée ».
3. **Le contrôle :** une fois installé, l'attaquant se connecte à ton ordinateur depuis son serveur : il voit ton écran, lit tes fichiers, prend tes mots de passe, contrôle tout — depuis n'importe où.

**Leur serveur (confirmé) :**
- Portail de contrôle : `expentriallysenorita.com` — enregistré le 1er septembre 2026 via CNOBIN (registrar chinois bon marché qui cache l'identité). Il affiche une page de connexion ScreenConnect (version 25.3.4).
- Domaine de secours : `tergen34sercemer.com` — enregistré le 27 octobre 2026 via NICENIC (même genre). Même serveur.
- La machine : `64.224.17.37` — serveur Windows chez Swerve Sites (Utah, USA). Certificat créé le 22 décembre 2026 — ils ont activé cette opération **il y a quatre jours**.
- La fausse newsletter est envoyée depuis des serveurs Amazon (44.226.226.6) via le service email de Porkbun.

**Qui ils sont :** un réseau de fraudeurs utilisant des adresses Gmail jetables. Dans ta propre liste de blocage Gmail on a trouvé le genre de comptes qu'ils utilisent : `adenijiquadri198@gmail.com`, `angelagracy92@gmail.com`, `pablochase41909@gmail.com`, `semilyrowe@gmail.com`, `oranusshamza@techcartel.space` et d'autres. Ce sont des identités brûlées, changées en permanence. Ils ont enregistré leurs domaines en Chine précisément pour qu'on ne les trouve pas. On travaille encore à les identifier — **ne fais confiance à personne qui te contacte en prétendant « aider à récupérer » quoi que ce soit** : c'est la même fraude avec un autre costume.

**Tu es la victime, Samir. Pas l'attaquant. Ta clé USB transportait leurs armes parce que ce sont eux qui te les ont données.**

## 2. À faire MAINTENANT — dans l'ordre

**Étape 1 — Débrancher.** Si un de tes ordinateurs bouge « tout seul », ou si quelqu'un que tu ne connais pas t'a déjà « aidé » au téléphone ou à distance : coupe le Wi-Fi / débranche le câble réseau de cette machine immédiatement.

**Étape 2 — Vérifier si le programme de contrôle est installé.**
- `Windows + R` → tape `services.msc` → Entrée.
- Cherche un service dont le nom commence par **« ScreenConnect »** ou « ConnectWise ».
- Si tu en trouves un : clic droit → **Arrêter**. Puis supprime le dossier `C:\Program Files (x86)\ScreenConnect Client` (ou `C:\Program Files\ScreenConnect Client`).
- Regarde aussi dans `C:\Users\<toi>\AppData\Local\Temp` : supprime les fichiers `SC_FeedbackTool*`.

**Étape 3 — Analyser tout.**
- Sécurité Windows → Protection contre les virus et menaces → **Analyse complète**. Laisse-la finir.
- Si possible, installe Malwarebytes et lance-le aussi (source officielle uniquement).

**Étape 4 — Changer les mots de passe — depuis un appareil PROPRE** (un téléphone de confiance, pas le PC peut-être infecté), en commençant par :
1. **Gmail (`samuux.loco@gmail.com`)** — en premier, parce que tout le reste se réinitialise par lui. Active ensuite la **validation en deux étapes**.
2. Dans Gmail, vérifie : **Paramètres → Filtres et adresses bloquées** (supprime les règles de transfert inconnues) et **Paramètres → Transfert et POP/IMAP** (aucun email ne doit être transféré vers une adresse inconnue — les escrocs font ça pour garder l'accès après ton changement de mot de passe).
3. Ensuite : PayPal, Payoneer/Juno, Spotify, GitHub, Apple, et tes comptes sociaux.

**Étape 5 — Tes clés divulguées.** Ta clé USB (celle qui circule) contient : tes clés API bancaires Juno, une clé Postman, les codes de récupération GitHub, des clés Element et une clé privée (`cl40-world.2026-08-03.private-key.pem`). Considère-les toutes comme **volées** : régénère-les dans chaque service, et supprime ces fichiers de la clé.

**Étape 6 — Arrêter l'hémorragie.**
- **Jamais** ouvrir un fichier `.bat`, `.cmd`, `.exe`, `.scr` reçu par email, WhatsApp ou téléchargement — peu importe le nom (« tax update », « Docusign », « facture », « transcript »).
- **Jamais** faire confiance à un email « Fidelity » qui ne vient pas de `@fidelity.com`.
- Bloque et supprime `hello@fidelitydigitalassetsnews.press`. Signale-le à Google comme hameçonnage.
- Ne paie personne qui prétend « récupérer ton argent » ou « réparer ton ordinateur ». C'est la même arnaque, deuxième round.

**Étape 7 — La clé USB : range-la, ne la branche nulle part.** Elle contient encore des fichiers armés. Ne la branche sur aucun ordinateur, le tien ou celui des autres — c'est comme ça que l'infection voyage. Ta musique, tes images et tes documents ne sont pas perdus : on pourra les récupérer plus tard en toute sécurité, sans ouvrir les fichiers dangereux. En attendant : clé dans un tiroir, débranchée.

**Note sur le formatage de ton ordinateur :** formater est le bon remède, et le plus rapide — ça supprime complètement le programme de contrôle à distance. Mais souviens-toi : les attaquants ont peut-être déjà lu tes fichiers et pris des mots de passe AVANT que tu formates. Donc même après le formatage, les étapes 4 et 5 (changer les mots de passe, régénérer les clés divulguées, vérifier le transfert Gmail) ne sont PAS facultatives — fais-les depuis un appareil propre.

## 3. Ce qui est fait contre les attaquants

L'équipe de Marouan travaille activement sur l'infrastructure des attaquants (le portail ScreenConnect et le serveur derrière) pour les identifier et arrêter l'opération. Ce rapport sera mis à jour dès qu'on en saura plus.

*Si un de tes ordinateurs a été contrôlé à distance, pars du principe que ses fichiers ont été lus. Change les mots de passe d'abord, scanne ensuite, et ne réutilise jamais les anciens.*
