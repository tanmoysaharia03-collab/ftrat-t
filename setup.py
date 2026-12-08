
cd ~/setup.py

cat > app.py <<'PY'
from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MONITOR | Security Dashboard</title>
<style>
*{box-sizing:border-box}
body{
 margin:0;background:#080d14;color:#e5edf7;
 font-family:Arial,sans-serif;padding:18px
}
header{border-bottom:1px solid #263548;padding:15px 0}
h1{color:#39e58c;letter-spacing:4px;margin:5px 0}
small{color:#8b9caf}
.container{max-width:850px;margin:auto}
.card{
 background:#101a27;border:1px solid #24364b;
 padding:18px;border-radius:12px;margin:16px 0
}
h3{color:#39e58c;margin-top:0}
button{
 background:#123c2b;color:#63f5a7;border:1px solid #278c58;
 padding:12px;border-radius:7px;width:100%;
 margin:6px 0;font-weight:bold
}
button.stop{background:#442020;color:#ffaaaa;border-color:#a44}
.status{color:#39e58c}
video{width:100%;border-radius:9px;background:#000;margin-top:10px}
pre{white-space:pre-wrap;overflow-wrap:anywhere;color:#a9c4dd}
.note{color:#a6b5c6;font-size:13px;line-height:1.6}
</style>
</head>
<body>
<div class="container">
<header>
<h1>MONITOR</h1>
<small>CONSENT-BASED DEVICE MONITORING</small>
</header>

<div class="card">
<h3>Privacy & Consent</h3>
<p class="note">
You control every permission. Camera, microphone and
location are requested only when you press their buttons.
Camera preview stays in this browser. Audio is not recorded
or uploaded. Location is displayed only on this page.
</p>
<p class="status" id="connection">● Dashboard ready</p>
</div>

<div class="card">
<h3>01 / Camera</h3>
<button onclick="startCamera()">Request Camera Permission</button>
<button class="stop" onclick="stopCamera()">Stop Camera</button>
<video id="video" autoplay playsinline muted></video>
<p id="cameraStatus" class="status">Camera: Not requested</p>
</div>

<div class="card">
<h3>02 / Microphone</h3>
<button onclick="requestMic()">Request Microphone Permission</button>
<p id="micStatus" class="status">Microphone: Not requested</p>
</div>

<div class="card">
<h3>03 / Location</h3>
<button onclick="getLocation()">Share My Location</button>
<p id="locationStatus" class="status">Location: Not requested</p>
<pre id="location"></pre>
</div>

<div class="card">
<h3>04 / Browser Device Information</h3>
<pre id="device"></pre>
</div>

<div class="card">
<h3>05 / Website Activity</h3>
<p>Interactions on this page: <b id="activity">0</b></p>
<p class="note">This counter tracks this website only, not other apps.</p>
</div>

<div class="card">
<h3>MONITOR Controls</h3>
<button class="stop" onclick="disconnect()">Disconnect All Permissions</button>
<p id="finalStatus" class="status">Session active</p>
</div>
</div>

<script>
let stream = null;
let activity = 0;
let disconnected = false;

function countActivity(){
 if(disconnected)return;
 activity++;
 document.getElementById('activity').textContent=activity;
}
document.addEventListener('click',countActivity);

async function startCamera(){
 if(disconnected)return;
 try{
  stream=await navigator.mediaDevices.getUserMedia({
   video:true,audio:false
  });
  document.getElementById('video').srcObject=stream;
  document.getElementById('cameraStatus').textContent=
   'Camera: Permission granted and preview active';
 }catch(e){
  document.getElementById('cameraStatus').textContent=
   'Camera unavailable: '+e.message;
 }
}

function stopCamera(){
 if(stream){
  stream.getTracks().forEach(t=>t.stop());
  stream=null;
 }
 document.getElementById('video').srcObject=null;
 document.getElementById('cameraStatus').textContent='Camera stopped';
}

async function requestMic(){
 if(disconnected)return;
 try{
  const s=await navigator.mediaDevices.getUserMedia({
   audio:true,video:false
  });
  s.getTracks().forEach(t=>t.stop());
  document.getElementById('micStatus').textContent=
   'Microphone: Permission granted; test ended, microphone stopped';
 }catch(e){
  document.getElementById('micStatus').textContent=
   'Microphone unavailable: '+e.message;
 }
}

function getLocation(){
 if(disconnected)return;
 if(!navigator.geolocation){
  document.getElementById('locationStatus').textContent=
   'Geolocation unavailable';
  return;
 }
 document.getElementById('locationStatus').textContent=
  'Waiting for permission...';
 navigator.geolocation.getCurrentPosition(
  p=>{
   document.getElementById('locationStatus').textContent=
    'Location permission granted';
   document.getElementById('location').textContent=
    'Latitude: '+p.coords.latitude+
    '\nLongitude: '+p.coords.longitude+
    '\nAccuracy: '+p.coords.accuracy+' meters';
  },
  e=>{
   document.getElementById('locationStatus').textContent=
    'Location unavailable: '+e.message;
  }
 );
}

function disconnect(){
 stopCamera();
 disconnected=true;
 document.getElementById('finalStatus').textContent=
  'Disconnected. Reload the page to start a new session.';
 document.getElementById('connection').textContent=
  '● Session ended';
}

document.getElementById('device').textContent=
 'Browser: '+navigator.userAgent+
 '\nPlatform: '+navigator.platform+
 '\nLanguage: '+navigator.language+
 '\nScreen: '+screen.width+' x '+screen.height+
 '\nOnline: '+navigator.onLine;
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    print("MONITOR started")
    print("Open http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False)
PY
