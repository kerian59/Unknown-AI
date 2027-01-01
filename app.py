#!/usr/bin/env python3
# UNKNOWN AI — application locale avec Ollama
# Lancement : python app.py
# Puis ouvrir : http://localhost:8000

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading
import time
import urllib.error
import urllib.request
import webbrowser

HOST = "127.0.0.1"
PORT = 8080
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "qwen2"

HTML = r"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>UNKNOWN AI</title>
<style>
:root{--bg:#09090f;--panel:#11111b;--panel2:#171725;--line:#28283a;--text:#f4f3fb;--muted:#9998ad;--purple:#8b5cf6;--pink:#c084fc}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at 70% -20%,#29204a 0,transparent 42%),var(--bg);color:var(--text);font:15px Inter,ui-sans-serif,system-ui,Segoe UI,Arial;min-height:100vh}
.app{display:flex;min-height:100vh}.sidebar{width:255px;flex:none;background:rgba(13,13,22,.94);border-right:1px solid var(--line);padding:24px 16px;display:flex;flex-direction:column;gap:25px}
.brand{display:flex;align-items:center;gap:11px;padding:4px 8px}.logo{width:39px;height:39px;border-radius:13px;background:linear-gradient(135deg,#7c3aed,#c084fc);display:grid;place-items:center;font-weight:900;font-size:19px;box-shadow:0 7px 25px #8b5cf644}.brand b{font-size:16px;letter-spacing:1.6px}.brand small{display:block;color:var(--muted);font-size:10px;letter-spacing:2px;margin-top:3px}
.section-label{font-size:10px;letter-spacing:1.8px;color:#77768c;padding:0 10px 8px;text-transform:uppercase}.nav{display:grid;gap:6px}.nav button{border:0;background:transparent;color:#aaa9bd;padding:12px 13px;border-radius:11px;text-align:left;display:flex;align-items:center;gap:12px;font:inherit;cursor:pointer;transition:.2s}.nav button:hover,.nav button.active{background:linear-gradient(100deg,#7541d533,#9b65e522);color:white}.nav .ico{width:21px;text-align:center;font-size:17px}.side-bottom{margin-top:auto;border:1px solid var(--line);background:#151521;border-radius:13px;padding:14px;color:var(--muted);font-size:12px;line-height:1.6}.side-bottom b{color:#e8ddff}
.main{flex:1;min-width:0}.topbar{height:72px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:0 34px;background:#0b0b13aa;backdrop-filter:blur(15px)}.crumb{color:var(--muted);font-size:13px}.status{border:1px solid #2e2942;background:#171324;border-radius:30px;padding:8px 12px;color:#c9b5ff;font-size:12px}.status i{display:inline-block;width:7px;height:7px;border-radius:50%;background:#a78bfa;margin-right:7px}
.content{max-width:1120px;margin:0 auto;padding:42px 34px 60px}.page{display:none}.page.active{display:block}.eyebrow{color:#bd9cff;font-size:11px;letter-spacing:2.4px;text-transform:uppercase;font-weight:700}.hero h1{font-size:clamp(34px,5vw,56px);line-height:1.05;letter-spacing:-2px;margin:13px 0}.gradient{background:linear-gradient(90deg,#fff,#c4a5ff 55%,#a78bfa);-webkit-background-clip:text;background-clip:text;color:transparent}.sub{color:var(--muted);font-size:15px;line-height:1.7;max-width:650px}.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:15px;margin-top:32px}.tool-card{background:linear-gradient(145deg,#171725,#11111a);border:1px solid var(--line);border-radius:17px;padding:20px;min-height:150px;cursor:pointer;transition:.2s;color:inherit;text-align:left;font:inherit}.tool-card:hover{border-color:#7950c9;transform:translateY(-2px)}.tool-icon{width:42px;height:42px;border-radius:13px;background:#8b5cf626;display:grid;place-items:center;font-size:21px;margin-bottom:16px}.tool-card b{display:block;margin-bottom:7px}.tool-card span:last-child{color:var(--muted);font-size:13px;line-height:1.5}
.page-head{display:flex;align-items:flex-start;justify-content:space-between;gap:20px;margin-bottom:25px}.page h2{font-size:30px;letter-spacing:-.7px;margin:8px 0}.panel{background:#12121d;border:1px solid var(--line);border-radius:18px;padding:20px}.chat-layout{display:flex;flex-direction:column;height:min(66vh,650px);min-height:430px}.messages{flex:1;overflow:auto;display:flex;flex-direction:column;gap:16px;padding:6px 3px 20px}.welcome{margin:auto;text-align:center;max-width:460px}.welcome .big{font-size:42px;margin-bottom:12px}.welcome h3{font-size:21px;margin:5px}.welcome p{color:var(--muted);line-height:1.6}.bubble{max-width:82%;padding:13px 16px;border-radius:15px;line-height:1.65;white-space:pre-wrap;overflow-wrap:anywhere}.bubble.user{align-self:flex-end;background:linear-gradient(135deg,#6037b3,#7c3aed);border-bottom-right-radius:4px}.bubble.assistant{align-self:flex-start;background:#1b1b2a;border:1px solid #2a293b;border-bottom-left-radius:4px}.composer{display:flex;gap:10px;border-top:1px solid var(--line);padding-top:15px}.composer textarea{flex:1;resize:none;min-height:48px;max-height:150px;border:1px solid #323247;border-radius:13px;background:#0d0d16;color:var(--text);padding:13px;font:inherit;outline:none}.composer textarea:focus{border-color:#8b5cf6}.send,.clear{border:0;border-radius:12px;padding:0 18px;background:linear-gradient(135deg,#7c3aed,#a855f7);color:white;font-weight:700;cursor:pointer}.send:disabled{opacity:.55;cursor:wait}.clear{background:#222232;border:1px solid var(--line);padding:9px 12px;font-weight:500}.notice{color:var(--muted);font-size:12px;margin:12px 3px 0}.empty-panel{padding:35px;text-align:center;color:var(--muted);line-height:1.7}.empty-panel .big{font-size:38px}.empty-panel h3{color:var(--text);margin-bottom:8px}
@media(max-width:760px){.sidebar{width:70px;padding:18px 9px}.brand{padding:0;justify-content:center}.brand .brandtext,.section-label,.nav .navtext,.side-bottom{display:none}.nav button{justify-content:center;padding:13px 5px}.nav .ico{font-size:19px}.topbar{padding:0 18px}.content{padding:30px 18px}.cards{grid-template-columns:1fr}.page-head{display:block}.status{font-size:10px}.bubble{max-width:94%}}
</style>
</head>
<body>
<div class="app">
<aside class="sidebar">
 <div class="brand"><div class="logo">U</div><div class="brandtext"><b>UNKNOWN AI</b><small>YOUR AI WORKSPACE</small></div></div>
 <div><div class="section-label">Espace de travail</div><nav class="nav">
  <button class="active" data-page="home"><span class="ico">⌂</span><span class="navtext">Accueil</span></button>
  <button data-page="chat"><span class="ico">✧</span><span class="navtext">Chat IA</span></button>
  <button data-page="images"><span class="ico">▧</span><span class="navtext">Images IA</span></button>
  <button data-page="videos"><span class="ico">▶</span><span class="navtext">Vidéos IA</span></button>
  <button data-page="voice"><span class="ico">♫</span><span class="navtext">Voix IA</span></button>
  <button data-page="history"><span class="ico">◷</span><span class="navtext">Historique</span></button>
 </nav></div>
 <div class="side-bottom"><b>UNKNOWN AI · BÊTA</b><br>Ton espace IA personnel.<br>Propulsé localement par Ollama.</div>
</aside>
<main class="main">
 <header class="topbar"><div class="crumb" id="crumb">Espace de travail / Accueil</div><div class="status"><i></i>Local · Ollama</div></header>
 <div class="content">
  <section class="page active" id="page-home"><div class="hero"><div class="eyebrow">Ton espace de création</div><h1><span class="gradient">L’intelligence,</span><br>sans limites.</h1><p class="sub">Bienvenue dans UNKNOWN AI, ton espace de travail propulsé localement par Ollama. Choisis un outil pour commencer.</p></div>
   <div class="cards">
	<button class="tool-card" data-go="chat"><span class="tool-icon">✧</span><b>Chat IA</b><span>Discute avec ton assistant IA local.</span></button>
	<button class="tool-card" data-go="images"><span class="tool-icon">▧</span><b>Images IA</b><span>Prépare tes idées visuelles et prompts.</span></button>
	<button class="tool-card" data-go="videos"><span class="tool-icon">▶</span><b>Vidéos IA</b><span>Organise un concept ou un scénario vidéo.</span></button>
	<button class="tool-card" data-go="voice"><span class="tool-icon">♫</span><b>Voix IA</b><span>Explore les usages de la synthèse vocale.</span></button>
	<button class="tool-card" data-go="history"><span class="tool-icon">◷</span><b>Historique</b><span>Retrouve cette session de conversation.</span></button>
   </div>
  </section>
  <section class="page" id="page-chat"><div class="page-head"><div><div class="eyebrow">Assistant local</div><h2>Chat IA</h2><div class="sub">Une conversation privée, traitée par Ollama sur cette machine.</div></div><button class="clear" id="clearChat">Nouvelle conversation</button></div>
   <div class="panel chat-layout"><div class="messages" id="messages"><div class="welcome" id="welcome"><div class="big">✧</div><h3>Que veux-tu explorer ?</h3><p>Envoie un message pour commencer une conversation avec <b>qwen2</b>.</p></div></div>
	<form class="composer" id="chatForm"><textarea id="prompt" rows="1" placeholder="Écris ton message…" aria-label="Ton message"></textarea><button class="send" id="sendButton" type="submit">Envoyer</button></form></div><div class="notice">Les messages sont envoyés à Ollama sur localhost et conservés uniquement dans cette page.</div>
  </section>
  <section class="page" id="page-images"><div class="eyebrow">Espace créatif</div><h2>Images IA</h2><div class="panel empty-panel"><div class="big">▧</div><h3>Prépare ton prochain visuel</h3><p>La génération d’images n’est pas configurée. Utilise le Chat IA pour concevoir un prompt ou une direction artistique.</p><button class="clear" data-go="chat">Ouvrir le Chat IA</button></div></section>
  <section class="page" id="page-videos"><div class="eyebrow">Espace créatif</div><h2>Vidéos IA</h2><div class="panel empty-panel"><div class="big">▶</div><h3>Donne vie à une idée</h3><p>Aucun moteur vidéo n’est configuré. Tu peux demander à l’assistant de rédiger un scénario ou un storyboard.</p><button class="clear" data-go="chat">Ouvrir le Chat IA</button></div></section>
  <section class="page" id="page-voice"><div class="eyebrow">Espace créatif</div><h2>Voix IA</h2><div class="panel empty-panel"><div class="big">♫</div><h3>Prépare une voix off</h3><p>Aucun moteur vocal n’est configuré. Demande à l’assistant de préparer un texte pour ta prochaine narration.</p><button class="clear" data-go="chat">Ouvrir le Chat IA</button></div></section>
  <section class="page" id="page-history"><div class="eyebrow">Tes échanges</div><h2>Historique</h2><div class="panel empty-panel" id="historyPanel"><div class="big">◷</div><h3>Aucun échange pour le moment</h3><p>Les messages de la conversation en cours apparaîtront ici.</p><button class="clear" data-go="chat">Commencer une conversation</button></div></section>
 </div>
</main>
</div>
<script>
const labels={home:'Accueil',chat:'Chat IA',images:'Images IA',videos:'Vidéos IA',voice:'Voix IA',history:'Historique'};
const messages=[];const messageBox=document.getElementById('messages');const form=document.getElementById('chatForm');const promptBox=document.getElementById('prompt');const sendButton=document.getElementById('sendButton');
function navigate(page){if(!labels[page])return;document.querySelectorAll('.page').forEach(el=>el.classList.toggle('active',el.id==='page-'+page));document.querySelectorAll('.nav [data-page]').forEach(el=>el.classList.toggle('active',el.dataset.page===page));document.getElementById('crumb').textContent='Espace de travail / '+labels[page];}
document.querySelectorAll('[data-page]').forEach(el=>el.addEventListener('click',()=>navigate(el.dataset.page)));
document.querySelectorAll('[data-go]').forEach(el=>el.addEventListener('click',()=>navigate(el.dataset.go)));
function addBubble(text,role){document.getElementById('welcome')?.remove();const bubble=document.createElement('div');bubble.className='bubble '+role;bubble.textContent=text;messageBox.appendChild(bubble);messageBox.scrollTop=messageBox.scrollHeight;return bubble;}
function updateHistory(){const panel=document.getElementById('historyPanel');if(!messages.length)return;panel.innerHTML='';const summary=document.createElement('p');summary.textContent=messages.length+' message(s) dans la conversation actuelle.';panel.appendChild(summary);const button=document.createElement('button');button.className='clear';button.textContent='Revenir au chat';button.addEventListener('click',()=>navigate('chat'));panel.appendChild(button);}
form.addEventListener('submit',async event=>{event.preventDefault();const text=promptBox.value.trim();if(!text||sendButton.disabled)return;promptBox.value='';promptBox.style.height='auto';messages.push({role:'user',content:text});addBubble(text,'user');const answer=addBubble('Réflexion en cours…','assistant');sendButton.disabled=true;sendButton.textContent='…';
 try{const response=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({messages})});const data=await response.json();if(!response.ok)throw new Error(data.error||'Erreur de communication avec Ollama.');const reply=data.message?.content||'Aucune réponse reçue.';answer.textContent=reply;messages.push({role:'assistant',content:reply});}
 catch(error){answer.textContent='Impossible de contacter Ollama : '+error.message+'\nVérifie qu’Ollama fonctionne et que le modèle qwen2 est installé.';}
 finally{sendButton.disabled=false;sendButton.textContent='Envoyer';promptBox.focus();updateHistory();}
});
promptBox.addEventListener('input',()=>{promptBox.style.height='auto';promptBox.style.height=Math.min(promptBox.scrollHeight,150)+'px';});
promptBox.addEventListener('keydown',event=>{if(event.key==='Enter'&&!event.shiftKey){event.preventDefault();form.requestSubmit();}});
document.getElementById('clearChat').addEventListener('click',()=>{messages.length=0;messageBox.innerHTML='<div class="welcome" id="welcome"><div class="big">✧</div><h3>Que veux-tu explorer ?</h3><p>Envoie un message pour commencer une conversation avec <b>qwen2</b>.</p></div>';document.getElementById('historyPanel').innerHTML='<div class="big">◷</div><h3>Aucun échange pour le moment</h3><p>Les messages de la conversation en cours apparaîtront ici.</p><button class="clear" data-go="chat">Commencer une conversation</button>';document.querySelector('#historyPanel [data-go]').addEventListener('click',()=>navigate('chat'));});
</script>
</body>
</html>"""


class Handler(BaseHTTPRequestHandler):
	def _send(self, status, body, content_type):
		encoded = body.encode("utf-8")
		self.send_response(status)
		self.send_header("Content-Type", content_type)
		self.send_header("Content-Length", str(len(encoded)))
		self.send_header("X-Content-Type-Options", "nosniff")
		self.end_headers()
		self.wfile.write(encoded)

	def do_GET(self):
		if self.path not in ("/", "/index.html"):
			self._send(404, "Not found", "text/plain; charset=utf-8")
			return
		self._send(200, HTML, "text/html; charset=utf-8")

	def do_POST(self):
		if self.path != "/api/chat":
			self._send(404, json.dumps({"error": "Route introuvable."}), "application/json; charset=utf-8")
			return
		try:
			length = int(self.headers.get("Content-Length", "0"))
			if not 0 < length <= 1_000_000:
				raise ValueError("Taille de requête invalide.")
			payload = json.loads(self.rfile.read(length))
			messages = payload.get("messages")
			if not isinstance(messages, list) or not messages:
				raise ValueError("La conversation est vide.")
			if any(not isinstance(m, dict) or m.get("role") not in ("user", "assistant") or not isinstance(m.get("content"), str) for m in messages):
				raise ValueError("Format de message invalide.")
			request_data = json.dumps({"model": MODEL, "messages": messages, "stream": False}).encode("utf-8")
			request = urllib.request.Request(OLLAMA_URL, data=request_data, headers={"Content-Type": "application/json"}, method="POST")
			with urllib.request.urlopen(request, timeout=180) as response:
				result = json.loads(response.read().decode("utf-8"))
			self._send(200, json.dumps(result, ensure_ascii=False), "application/json; charset=utf-8")
		except ValueError as error:
			self._send(400, json.dumps({"error": str(error)}, ensure_ascii=False), "application/json; charset=utf-8")
		except urllib.error.HTTPError as error:
			detail = error.read().decode("utf-8", errors="replace")[:500]
			self._send(502, json.dumps({"error": "Ollama a renvoyé une erreur : " + detail}, ensure_ascii=False), "application/json; charset=utf-8")
		except (urllib.error.URLError, TimeoutError) as error:
			self._send(502, json.dumps({"error": "Connexion à Ollama impossible : " + str(error)}, ensure_ascii=False), "application/json; charset=utf-8")
		except (json.JSONDecodeError, UnicodeDecodeError):
			self._send(400, json.dumps({"error": "JSON invalide."}, ensure_ascii=False), "application/json; charset=utf-8")

	def log_message(self, format, *args):
		print("[%s] %s" % (self.log_date_time_string(), format % args))


def open_browser():
	time.sleep(1)
	webbrowser.open(f"http://{HOST}:{PORT}")


if __name__ == "__main__":
	import os

PORT = int(os.environ.get("PORT", 8080))
server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
	print(f"UNKNOWN AI disponible sur http://{HOST}:{PORT}")
	threading.Thread(target=open_browser, daemon=True).start()
	try:
		server.serve_forever()
	except KeyboardInterrupt:
		print("\nArrêt du serveur.")
	finally:
		server.server_close()
