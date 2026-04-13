import re

with open('/Users/preethipansy/Desktop/sibunesh_game/index.html', 'r') as f:
    original = f.read()

# Extract the categories object
cat_match = re.search(r'(const categories = \{.*?\n\};)', original, re.DOTALL)
if not cat_match:
    print("Could not find categories object!!")
    exit(1)
categories_code = cat_match.group(1)

new_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Sibunesh's Imposter Game</title>
  <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Poppins:wght@400;600;700&display=swap" rel="stylesheet" />
  
  <!-- Firebase SDK Base -->
  <script src="https://www.gstatic.com/firebasejs/10.7.1/firebase-app-compat.js"></script>
  <!-- Firebase Realtime Database -->
  <script src="https://www.gstatic.com/firebasejs/10.7.1/firebase-database-compat.js"></script>

  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{
      --red: #ff3860;
      --dark: #0d0d1a;
      --card: #13132b;
      --accent: #7c3aed;
      --accent2: #f59e0b;
      --text: #e2e8f0;
      --muted: #94a3b8;
    }}
    body {{
      font-family: 'Poppins', sans-serif;
      background: var(--dark); color: var(--text);
      min-height: 100vh; overflow-x: hidden;
    }}
    /* ===== STARS BG ===== */
    .stars {{ position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 0; overflow: hidden; }}
    .star {{ position: absolute; background: #fff; border-radius: 50%; animation: twinkle var(--dur, 3s) infinite alternate; }}
    @keyframes twinkle {{ from {{ opacity: 0.1; }} to {{ opacity: 0.9; }} }}

    /* ===== SCREENS ===== */
    .screen {{
      position: fixed; inset: 0; z-index: 10;
      display: flex; align-items: center; justify-content: center;
      flex-direction: column; transition: opacity 0.6s, transform 0.6s;
    }}
    .screen.hidden {{ opacity: 0; pointer-events: none; transform: scale(0.95); }}

    /* ===== INTRO SCREEN ===== */
    #intro {{ background: radial-gradient(ellipse at center, #1a0533 0%, #0d0d1a 70%); }}
    .intro-glow {{
      position: absolute; width: 500px; height: 500px;
      background: radial-gradient(circle, rgba(124,58,237,0.35) 0%, transparent 70%);
      border-radius: 50%; animation: pulseGlow 3s infinite;
    }}
    @keyframes pulseGlow {{
      0%,100% {{ transform: scale(1); opacity: 0.6; }}
      50% {{ transform: scale(1.2); opacity: 1; }}
    }}
    .intro-content {{ position: relative; z-index: 2; display: flex; flex-direction: column; align-items: center; gap: 18px; }}
    .presents-badge {{ font-size: 0.75rem; font-weight: 600; letter-spacing: 4px; color: var(--accent2); text-transform: uppercase; animation: fadeSlideDown 0.8s ease forwards; opacity: 0; }}
    @keyframes fadeSlideDown {{ from {{ opacity: 0; transform: translateY(-20px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .intro-title {{ font-family: 'Orbitron', monospace; font-size: clamp(2.5rem, 8vw, 5.5rem); font-weight: 900; letter-spacing: 0.08em; text-align: center; background: linear-gradient(135deg, #fff 0%, #c4b5fd 40%, #f59e0b 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; animation: fadeSlideUp 1s 0.3s ease forwards; opacity: 0; line-height: 1.1; }}
    @keyframes fadeSlideUp {{ from {{ opacity: 0; transform: translateY(30px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .subtitle-tag {{ font-size: clamp(0.85rem, 2.5vw, 1.1rem); color: var(--red); letter-spacing: 3px; text-transform: uppercase; animation: fadeSlideUp 1s 0.6s ease forwards; opacity: 0; font-weight: 600; }}
    
    .avatar-wrap {{ position: relative; width: 140px; height: 140px; animation: fadeSlideUp 1s 0.9s ease forwards; opacity: 0; margin-bottom: 20px; }}
    .avatar-ring {{ position: absolute; inset: -8px; border: 3px solid transparent; border-radius: 50%; background: linear-gradient(#0d0d1a, #0d0d1a) padding-box, linear-gradient(135deg, var(--accent), var(--accent2)) border-box; animation: spinRing 4s linear infinite; }}
    @keyframes spinRing {{ to {{ transform: rotate(360deg); }} }}
    .avatar-img {{ width: 140px; height: 140px; border-radius: 50%; object-fit: cover; position: relative; z-index: 1; display: block; }}
    
    /* INPUTS */
    .input-group {{ width: 100%; max-width: 320px; animation: fadeSlideUp 1s 1.2s ease forwards; opacity: 0; }}
    .auth-input {{ width: 100%; padding: 14px 20px; border-radius: 100px; border: 2px solid rgba(124,58,237,0.3); background: rgba(0,0,0,0.3); color: #fff; font-size: 1rem; text-align: center; font-family: 'Poppins'; outline: none; transition: 0.3s; margin-bottom: 12px; }}
    .auth-input:focus {{ border-color: var(--accent); box-shadow: 0 0 15px rgba(124,58,237,0.5); }}

    .play-btns {{ display: flex; flex-direction: column; gap: 12px; width: 100%; max-width: 320px; animation: fadeSlideUp 1s 1.5s ease forwards; opacity: 0; }}
    .play-btn {{ padding: 14px 28px; border-radius: 100px; border: none; cursor: pointer; font-family: 'Orbitron', monospace; font-size: 1.1rem; font-weight: 700; letter-spacing: 1px; color: #fff; transition: transform 0.2s; text-transform: uppercase; width: 100%; }}
    .play-btn:disabled {{ opacity: 0.5; cursor: not-allowed; }}
    .play-btn.imp-btn {{ background: linear-gradient(135deg, var(--accent), var(--red)); box-shadow: 0 0 20px rgba(124,58,237,0.4); }}
    .play-btn.mafia-btn {{ background: linear-gradient(135deg, #10b981, #059669); box-shadow: 0 0 20px rgba(16,185,129,0.4); }}
    .play-btn:hover:not(:disabled) {{ transform: scale(1.04); }}

    /* COMMON CARDS (Setup, Join, Lobby, Game) */
    .game-card {{ background: var(--card); border: 1px solid rgba(124,58,237,0.25); border-radius: 24px; padding: 36px 40px; width: 90%; max-width: 520px; box-shadow: 0 8px 60px rgba(0,0,0,0.5); }}
    
    .card-title {{ font-family: 'Orbitron', monospace; font-size: 1.6rem; font-weight: 900; text-align: center; margin-bottom: 8px; background: linear-gradient(135deg, #fff, #c4b5fd); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }}
    .card-sub {{ text-align: center; color: var(--muted); font-size: 0.85rem; margin-bottom: 28px; }}

    /* Lobby details */
    .room-code-display {{ text-align: center; font-family: 'Orbitron'; font-size: 3.5rem; font-weight: 900; color: var(--accent2); letter-spacing: 5px; text-shadow: 0 0 20px rgba(245,158,11,0.4); }}
    .lobby-players {{ margin: 20px 0; max-height: 200px; overflow-y: auto; background: rgba(0,0,0,0.2); border-radius: 12px; padding: 15px; border: 1px solid rgba(255,255,255,0.05); }}
    .lobby-player-row {{ display: flex; align-items: center; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); }}
    .lobby-player-row:last-child {{ border-bottom: none; }}
    .host-badge {{ background: var(--accent); font-size: 0.6rem; padding: 2px 6px; border-radius: 4px; }}
    
    .voice-hint {{ background: rgba(16,185,129,0.1); border: 1px solid rgba(16,185,129,0.3); color: #34d399; padding: 12px; border-radius: 12px; text-align: center; font-size: 0.8rem; margin: 15px 0; }}
    
    /* Reveal Card (Game) */
    .reveal-box {{ background: linear-gradient(135deg, #1e1e38, #13132b); border: 2px solid var(--accent); border-radius: 20px; padding: 40px 20px; text-align: center; margin: 20px 0; box-shadow: 0 10px 40px rgba(124,58,237,0.3); transition: 0.3s; }}
    .reveal-box.imposter {{ border-color: var(--red); box-shadow: 0 10px 40px rgba(255,56,96,0.3); background: linear-gradient(135deg, #3a0d16, #13132b); }}
    .reveal-role-name {{ font-family: 'Orbitron'; font-size: 2.2rem; font-weight: 900; color: #fff; margin-top: 10px; }}
    .imposter .reveal-role-name {{ color: var(--red); }}
    
    /* Setup controls */
    .form-group {{ margin-bottom: 22px; }}
    .form-label {{ display: block; margin-bottom: 10px; font-size: 0.85rem; font-weight: 600; color: var(--muted); letter-spacing: 1.5px; text-transform: uppercase; }}
    .num-selector {{ display: flex; align-items: center; gap: 12px; }}
    .num-btn {{ width: 44px; height: 44px; border-radius: 12px; border: 1px solid rgba(124,58,237,0.4); background: rgba(124,58,237,0.15); color: var(--text); font-size: 1.3rem; cursor: pointer; display: flex; align-items: center; justify-content: center; }}
    .num-display {{ flex: 1; text-align: center; font-family: 'Orbitron', monospace; font-size: 2rem; font-weight: 900; color: var(--accent2); }}
    .category-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }}
    .cat-btn {{ padding: 12px 10px; border-radius: 14px; border: 1.5px solid rgba(255,255,255,0.08); background: rgba(255,255,255,0.04); color: var(--text); cursor: pointer; font-size: 0.82rem; font-weight: 600; text-align: center; display: flex; flex-direction: column; align-items: center; gap: 6px; }}
    .cat-btn.selected {{ border-color: var(--accent); background: rgba(124,58,237,0.25); color: #fff; box-shadow: 0 0 18px rgba(124,58,237,0.4); }}
    .cat-icon {{ font-size: 1.6rem; }}
    .start-btn {{ width: 100%; padding: 15px; border-radius: 14px; border: none; background: linear-gradient(135deg, var(--accent), var(--red)); color: #fff; font-family: 'Orbitron', monospace; font-size: 1rem; font-weight: 700; letter-spacing: 2px; cursor: pointer; margin-top: 10px; text-transform: uppercase; }}
    .start-btn:disabled {{ opacity: 0.4; cursor: not-allowed; }}
  </style>
</head>
<body>

<div class="stars" id="stars"></div>

<!-- 1. INTRO SCREEN -->
<div class="screen" id="intro">
  <div class="intro-glow"></div>
  <div class="intro-content">
    <p class="presents-badge">✦ presents ✦</p>
    <h1 class="intro-title">SIBUNESH</h1>
    <p class="subtitle-tag">MULTIPLAYER IMPOSTER</p>

    <div class="avatar-wrap">
      <div class="avatar-ring"></div>
      <img class="avatar-img" src="sibunesh.jpg" alt="Sibunesh" />
    </div>

    <div class="input-group">
      <input type="text" id="playerNameInput" class="auth-input" placeholder="Enter Your Name" maxlength="15" autocomplete="off" />
    </div>

    <div class="play-btns">
      <button class="play-btn imp-btn" onclick="hostGame()">🔥 HOST GAME</button>
      <button class="play-btn mafia-btn" onclick="showScreen('join')">🤝 JOIN GAME</button>
    </div>
  </div>
</div>

<!-- 2. JOIN SCREEN -->
<div class="screen hidden" id="join">
  <div class="game-card">
    <h2 class="card-title">JOIN GAME</h2>
    <p class="card-sub">Enter the 4-digit room code</p>
    <input type="number" id="roomCodeInput" class="auth-input" placeholder="Room Code" style="font-family:'Orbitron'; font-size:1.5rem; letter-spacing:3px;" />
    <button class="start-btn" onclick="joinGame()">JOIN ROOM</button>
    <button class="play-btn" style="background:transparent; margin-top:10px; color:var(--muted); font-size:0.8rem;" onclick="showScreen('intro')">Cancel</button>
  </div>
</div>

<!-- 3. LOBBY SCREEN -->
<div class="screen hidden" id="lobby">
  <div class="game-card">
    <h2 class="card-title">ROOM LOBBY</h2>
    <p class="card-sub">Tell your friends to join with code:</p>
    
    <div class="room-code-display" id="lobbyRoomCode">----</div>
    
    <div class="lobby-players" id="lobbyPlayersList">
      <!-- Players injected here -->
    </div>
    
    <p class="card-sub" id="lobbyStatusText">Waiting for Host...</p>
    
    <div id="hostControls" style="display:none;">
      <button class="start-btn" onclick="showScreen('setup')">SETUP GAME ⚙️</button>
    </div>
  </div>
</div>

<!-- 4. SETUP SCREEN (Host Only) -->
<div class="screen hidden" id="setup">
  <div class="game-card">
    <h2 class="card-title" id="setupTitle">⚙ GAME SETUP</h2>
    <p class="card-sub">Configure the game</p>
    
    <div class="form-group" style="text-align:center; margin-bottom: 20px;">
      <button class="cat-btn" style="display:inline-block; margin-right:10px;" id="mode-imposter" onclick="setGameMode('imposter')">🔴 IMPOSTER</button>
      <button class="cat-btn" style="display:inline-block;" id="mode-mafia" onclick="setGameMode('mafia')">🕵️ MAFIA</button>
    </div>

    <!-- For Imposter, num players is derived from lobby count automatically -->
    <div class="form-group">
      <label class="form-label" id="imposterLabel">🔴 Number of Imposters (Min 1)</label>
      <div class="num-selector">
        <button class="num-btn" onclick="changeVal('imposters', -1)">−</button>
        <div class="num-display" id="impostersVal">1</div>
        <button class="num-btn" onclick="changeVal('imposters', 1)">+</button>
      </div>
    </div>

    <div class="form-group" id="categoryGroup">
      <label class="form-label">🎭 Choose Category</label>
      <div class="category-grid">
        <button class="cat-btn selected" onclick="selectCat('movies')" id="cat-movies"><span class="cat-icon">🎬</span>Tamil Movies</button>
        <button class="cat-btn" onclick="selectCat('heroes')" id="cat-heroes"><span class="cat-icon">⭐</span>Tamil Heroes</button>
        <button class="cat-btn" onclick="selectCat('songs')" id="cat-songs"><span class="cat-icon">🎵</span>Tamil Songs</button>
        <button class="cat-btn" onclick="selectCat('cricketers')" id="cat-cricketers"><span class="cat-icon">🏏</span>Tamil Cricketers</button>
        <button class="cat-btn" onclick="selectCat('directors')" id="cat-directors"><span class="cat-icon">🎥</span>Tamil Directors</button>
      </div>
    </div>

    <button class="start-btn" id="startBtn" onclick="assignRolesAndStart()">GENERATE ROLES & START</button>
    <button class="play-btn" style="background:transparent; margin-top:10px; color:var(--muted); font-size:0.8rem;" onclick="showScreen('lobby')">Back to Lobby</button>
  </div>
</div>

<!-- 5. GAME SCREEN (Player View) -->
<div class="screen hidden" id="game">
  <div class="game-card">
    <h2 class="card-title">YOUR ROLE</h2>
    <p class="card-sub">Secret Role Assigned</p>
    
    <div class="voice-hint">
      📞 Don't forget to join the WhatsApp/Discord Voice Call!
    </div>

    <div class="reveal-box" id="roleRevealBox">
      <div style="font-size:3rem;" id="roleEmoji">❓</div>
      <div class="reveal-role-name" id="roleNameText">Tap to Reveal</div>
    </div>
    
    <p style="text-align:center; font-size:0.8rem; color:var(--muted); margin-bottom:15px;">Keep this screen a secret to yourself.</p>

    <div id="gameHostControls" style="display:none; margin-top: 20px; border-top:1px solid rgba(255,255,255,0.1); padding-top:20px;">
      <button class="start-btn" style="background:var(--accent2);" onclick="endRound()">END ROUND / NEW GAME</button>
    </div>
  </div>
</div>

<script>
// ==========================================
// ⚠️ USER: PASTE YOUR FIREBASE CONFIG HERE
// ==========================================
const firebaseConfig = {{
  // apiKey: "YOUR_API_KEY",
  // authDomain: "YOUR_PROJECT.firebaseapp.com",
  // databaseURL: "https://YOUR_PROJECT-default-rtdb.firebaseio.com",
  // projectId: "YOUR_PROJECT",
  // storageBucket: "YOUR_PROJECT.appspot.com",
  // messagingSenderId: "123456789",
  // appId: "1:123456789:web:abcdef"
}};

// Initialize Firebase only if config is provided
let db = null;
if (firebaseConfig.apiKey) {{
  firebase.initializeApp(firebaseConfig);
  db = firebase.database();
}}

// ===== STARS ANIMATION =====
const starsContainer = document.getElementById('stars');
for (let i = 0; i < 120; i++) {{
  const s = document.createElement('div');
  s.className = 'star';
  const size = Math.random() * 2.5 + 0.5;
  s.style.cssText = `width:${{size}}px; height:${{size}}px; top:${{Math.random()*100}}%; left:${{Math.random()*100}}%; --dur:${{(Math.random()*3+1.5).toFixed(1)}}s; animation-delay:${{(Math.random()*3).toFixed(1)}}s;`;
  starsContainer.appendChild(s);
}}

// ===== GLOBAL STATE =====
let playerId = localStorage.getItem('sibunesh_playerId');
if (!playerId) {{
  playerId = 'p_' + Math.random().toString(36).substr(2, 9);
  localStorage.setItem('sibunesh_playerId', playerId);
}}
let playerName = '';
let currentRoomCode = null;
let isHost = false;
let roomDataListeners = [];

// Game Settings
let gameMode = 'imposter';
let numImposters = 1;
let selectedCat = 'movies';
let localLobbyPlayerCount = 0;

{categories_code}

// ===== HELPERS =====
function showScreen(id) {{
  document.querySelectorAll('.screen').forEach(s => s.classList.add('hidden'));
  document.getElementById(id).classList.remove('hidden');
}}

function shuffle(arr) {{
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {{
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }}
  return a;
}}

function getPlayerName() {{
  const input = document.getElementById('playerNameInput').value.trim();
  if(!input) return alert("Please enter your name!");
  playerName = input;
  return true;
}}

// ===== FIREBASE MULTIPLAYER LOGIC =====

function checkDB() {{
  if(!db) {{
    alert("Firebase config is missing! Please add it to index.html to play multiplayer.");
    return false;
  }}
  return true;
}}

function hostGame() {{
  if(!getPlayerName() || !checkDB()) return;
  isHost = true;
  currentRoomCode = Math.floor(1000 + Math.random() * 9000).toString();
  
  const roomRef = db.ref('rooms/' + currentRoomCode);
  roomRef.set({{
    status: 'waiting',
    hostId: playerId,
    settings: {{ mode: 'imposter' }},
    players: {{
      [playerId]: {{ name: playerName, isHost: true, role: '', word: '' }}
    }}
  }}).then(() => {{
    initRoomListener();
    showLobby();
  }});
  
  // Cleanup if they disconnect
  roomRef.child('players').child(playerId).onDisconnect().remove();
}}

function joinGame() {{
  if(!getPlayerName() || !checkDB()) return;
  const code = document.getElementById('roomCodeInput').value.trim();
  if(code.length !== 4) return alert("Enter a valid 4-digit code.");
  
  const roomRef = db.ref('rooms/' + code);
  roomRef.once('value', snapshot => {{
    if(snapshot.exists()) {{
      currentRoomCode = code;
      isHost = false;
      // Join Room
      roomRef.child('players').child(playerId).set({{
        name: playerName, isHost: false, role: '', word: ''
      }});
      roomRef.child('players').child(playerId).onDisconnect().remove();
      initRoomListener();
      showLobby();
    }} else {{
      alert("Room not found!");
    }}
  }});
}}

function showLobby() {{
  showScreen('lobby');
  document.getElementById('lobbyRoomCode').textContent = currentRoomCode;
  document.getElementById('hostControls').style.display = isHost ? 'block' : 'none';
  document.getElementById('lobbyStatusText').textContent = isHost ? "Wait for players, then Setup Game" : "Waiting for Host to start the game...";
}}

function initRoomListener() {{
  if(!db || !currentRoomCode) return;
  const roomRef = db.ref('rooms/' + currentRoomCode);
  
  roomRef.on('value', snapshot => {{
    const data = snapshot.val();
    if(!data) {{
       // Room deleted
       alert("Room was closed.");
       window.location.reload();
       return;
    }}
    
    // Update Lobby Player List
    const players = data.players || {{}};
    localLobbyPlayerCount = Object.keys(players).length;
    
    let html = '';
    for(let pid in players) {{
      const p = players[pid];
      html += `<div class="lobby-player-row"><span>${{p.name}}</span> ${{p.isHost ? '<span class="host-badge">HOST</span>' : ''}}</div>`;
    }}
    document.getElementById('lobbyPlayersList').innerHTML = html;
    
    // Check Status Transition
    if(data.status === 'playing') {{
       showGameScreen(players[playerId]);
    }} else if(data.status === 'waiting') {{
       // Back to Lobby logic
       if(!document.getElementById('setup').classList.contains('hidden') && !isHost) {{
          showLobby();
       }} else if (!document.getElementById('lobby').classList.contains('hidden') === false && !document.getElementById('setup').classList.contains('hidden') === false) {{
          showLobby();
       }}
    }}
  }});
}}

// ===== SETUP & START (HOST) =====
function setGameMode(mode) {{
  gameMode = mode;
  document.getElementById('mode-imposter').classList.toggle('selected', mode === 'imposter');
  document.getElementById('mode-mafia').classList.toggle('selected', mode === 'mafia');
  document.getElementById('categoryGroup').style.display = mode === 'imposter' ? 'block' : 'none';
}}

function changeVal(type, delta) {{
  if(type === 'imposters') {{
    numImposters = Math.max(1, Math.min(localLobbyPlayerCount - 2, numImposters + delta));
    document.getElementById('impostersVal').textContent = numImposters;
  }}
}}

function selectCat(cat) {{
  selectedCat = cat;
  document.querySelectorAll('#categoryGroup .cat-btn').forEach(b => b.classList.remove('selected'));
  document.getElementById('cat-' + cat).classList.add('selected');
}}

function assignRolesAndStart() {{
  if(localLobbyPlayerCount < 3) {{
    return alert("Need at least 3 players to start!");
  }}
  if(numImposters >= localLobbyPlayerCount - 1) {{
    return alert("Too many imposters for this number of players.");
  }}
  
  db.ref('rooms/' + currentRoomCode).once('value', snapshot => {{
    const data = snapshot.val();
    const players = data.players || {{}};
    const pids = Object.keys(players);
    
    let rolesArray = [];
    if(gameMode === 'imposter') {{
      const secretWord = shuffle(categories[selectedCat])[0];
      const imposterIndices = shuffle([...Array(pids.length).keys()]).slice(0, numImposters);
      for(let i=0; i<pids.length; i++) {{
        rolesArray.push(imposterIndices.includes(i) ? 'IMPOSTER' : secretWord);
      }}
    }} else {{
      for(let i=0; i<numImposters; i++) rolesArray.push('MAFIA');
      rolesArray.push('DOCTOR');
      rolesArray.push('DETECTIVE');
      while(rolesArray.length < pids.length) rolesArray.push('VILLAGER');
      rolesArray = shuffle(rolesArray);
    }}
    
    let updates = {{}};
    updates[`rooms/${{currentRoomCode}}/status`] = 'playing';
    updates[`rooms/${{currentRoomCode}}/settings/mode`] = gameMode;
    
    for(let i=0; i<pids.length; i++) {{
       updates[`rooms/${{currentRoomCode}}/players/${{pids[i]}}/role`] = rolesArray[i];
    }}
    
    db.ref().update(updates);
  }});
}}

function endRound() {{
  if(confirm("End the game and return everyone to lobby?")) {{
    db.ref('rooms/' + currentRoomCode + '/status').set('waiting');
  }}
}}

// ===== GAME SCREEN =====
function showGameScreen(myPlayerData) {{
  showScreen('game');
  document.getElementById('gameHostControls').style.display = isHost ? 'block' : 'none';
  
  const box = document.getElementById('roleRevealBox');
  const roleName = document.getElementById('roleNameText');
  const roleEmoji = document.getElementById('roleEmoji');
  
  let role = myPlayerData.role;
  let isBad = role === 'IMPOSTER' || role === 'MAFIA';
  
  box.onclick = () => {{
    box.classList.toggle('imposter', isBad);
    roleName.textContent = role;
    
    if(isBad) {{
      roleEmoji.textContent = '🔪';
    }} else {{
      if(role === 'DOCTOR') roleEmoji.textContent = '💊';
      else if(role === 'DETECTIVE') roleEmoji.textContent = '🔍';
      else if(role === 'VILLAGER') roleEmoji.textContent = '🧑‍🌾';
      else roleEmoji.textContent = '🎯'; // Imposter crew word
    }}
  }};
  
  // reset state
  box.classList.remove('imposter');
  roleName.textContent = "Tap to Reveal";
  roleEmoji.textContent = "❓";
}}

</script>
</body>
</html>
"""

with open('/Users/preethipansy/Desktop/sibunesh_game/index.html', 'w') as f:
    f.write(new_html)

print("Updated perfectly.")
