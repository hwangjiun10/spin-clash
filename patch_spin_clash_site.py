from pathlib import Path

page = Path("dist/index.html")
source = page.read_text(encoding="utf-8")

old = """function endGame(loser,why){if(state==='ended')return;state='ended';winnerIndex=loser===0?1:0;finishReason=why;if(!adminMode)coins+=onlineRole==='host'?(winnerIndex===0?350:150):onlineRole==='guest'?(winnerIndex===1?350:150):450;if(cpuMode&&winnerIndex===0){cpuWins++;save();$('cpuProgress').textContent='CPU 도전 기록 · '+cpuWins+'승';}updateCoins();const winnerName=cpuMode?(winnerIndex===0?'PLAYER ONE':'CPU · '+cpuCurrentOpponent):'PLAYER '+(winnerIndex+1);const victoryTitle=`${winnerName} WIN!`,victoryMessage=why+(cpuMode?' · CPU 도전 '+cpuWins+'승':'')+(adminMode?' · 관리자 시험 대전: 보상 없음':' · 코인 보상 지급!');if(why.includes('BURST'))setTimeout(()=>{if(state==='ended')showGameDialog(victoryTitle,victoryMessage);},900);else showGameDialog(victoryTitle,victoryMessage);playSfx('win');if(onlineRole==='host')sendNet({type:'result',winner:winnerIndex,why});}"""
new = """function matchCoinReward(){if(adminMode)return 0;if(cpuMode){if(winnerIndex!==0)return 0;return ({easy:100,normal:300,hard:500})[cpuDifficulty]??300;}if(onlineRole==='host')return winnerIndex===0?350:150;if(onlineRole==='guest')return winnerIndex===1?350:150;return 0;}
function endGame(loser,why){if(state==='ended')return;state='ended';winnerIndex=loser===0?1:0;finishReason=why;const coinReward=matchCoinReward();coins+=coinReward;if(cpuMode&&winnerIndex===0){cpuWins++;save();$('cpuProgress').textContent='CPU 도전 기록 · '+cpuWins+'승';}updateCoins();const winnerName=cpuMode?(winnerIndex===0?'PLAYER ONE':'CPU · '+cpuCurrentOpponent):'PLAYER '+(winnerIndex+1);const victoryTitle=`${winnerName} WIN!`;let rewardText;if(adminMode)rewardText='관리자 시험 대전: 보상 없음';else if(cpuMode)rewardText=coinReward?`CPU ${({easy:'쉬움',normal:'보통',hard:'어려움'})[cpuDifficulty]||'보통'} 승리 보상 +${coinReward}코인`:'CPU 대전 패배: 코인 보상 없음';else if(onlineRole)rewardText=`온라인 대전 보상 +${coinReward}코인`;else rewardText='한 기기 2인 대전: 코인 보상 없음';const victoryMessage=why+(cpuMode?' · CPU 도전 '+cpuWins+'승':'')+' · '+rewardText;if(why.includes('BURST'))setTimeout(()=>{if(state==='ended')showGameDialog(victoryTitle,victoryMessage);},900);else showGameDialog(victoryTitle,victoryMessage);playSfx('win');if(onlineRole==='host')sendNet({type:'result',winner:winnerIndex,why});}"""
if old not in source:
    raise SystemExit("Expected original endGame() code not found in dist/index.html")
source = source.replace(old, new, 1)

css = """
/* Readable battle bay details: higher contrast, larger type, distinct player colors */
.hud-buildline{display:block;font-size:clamp(10px,.9vw,12px);font-weight:950;line-height:1.45;letter-spacing:0;color:#24495e!important;opacity:1!important;background:rgba(255,255,255,.94);border:1px solid #bfd1df;border-left:4px solid #0a9fbd;border-radius:8px;padding:5px 7px;margin:4px 0 7px;box-shadow:0 2px 9px rgba(13,38,60,.14);text-shadow:none;}
.hud.right .hud-buildline{color:#71354a!important;border-left-color:#df547c;background:rgba(255,255,255,.96);}
@media (orientation:landscape) and (max-height:500px){.hud-buildline{font-size:10px;padding:3px 5px;margin:3px 0 5px;line-height:1.35;}}
"""
if "/* Readable battle bay details:" not in source:
    if "</style>" not in source:
        raise SystemExit("Could not find </style> in index.html")
    source = source.replace("</style>", css + "\n</style>", 1)

small = "clamp(100px,12vw,148px)"
large = "clamp(110px,13vw,158px)"
if small not in source:
    raise SystemExit("Desktop joystick sizing anchor not found")
source = source.replace(small, large)

mobile_small = "clamp(76px,18vh,102px)"
mobile_large = "clamp(84px,19vh,112px)"
if mobile_small not in source:
    raise SystemExit("Landscape joystick sizing anchor not found")
source = source.replace(mobile_small, mobile_large)

page.write_text(source, encoding="utf-8")

sw = Path("dist/sw.js")
sw_source = sw.read_text(encoding="utf-8")
if "spin-clash-shell-v3" not in sw_source:
    raise SystemExit("Expected service-worker cache version v3 not found")
sw.write_text(sw_source.replace("spin-clash-shell-v3", "spin-clash-shell-v5", 1), encoding="utf-8")
print("Applied CPU rewards, local-versus no-reward rule, readable HUD, larger joysticks, and cache v4.")
