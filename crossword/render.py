"""Puzzle JSON -> one self-contained playable HTML page."""
import html
import json

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>News crossword {date}</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:760px;margin:1rem auto;padding:0 1rem}}
table{{border-collapse:collapse}} td{{width:34px;height:34px;border:1px solid #444;position:relative;padding:0}}
td.block{{background:#222}} td span{{position:absolute;top:0;left:2px;font-size:9px}}
input{{width:100%;height:100%;border:0;text-align:center;font-size:18px;text-transform:uppercase;box-sizing:border-box}}
input.ok{{background:#cfc}} input.bad{{background:#fcc}} li{{margin:.3rem 0}}
</style></head><body>
<h1>News crossword, {date}</h1>{banner}
<table id="grid"></table>
<p><button onclick="check()">Check</button> <button onclick="reveal()">Reveal</button></p>
<h2>Across</h2><ul>{across}</ul><h2>Down</h2><ul>{down}</ul>
<script>
const rows={rows}, numbers={numbers}, inputs=[], at={{}};
let down=false;  // typing direction; click a cell again to switch
const step=(i,n)=>at[(i.r+(down?n:0))+','+(i.c+(down?0:n))];
rows.forEach((row,r)=>{{const tr=document.getElementById('grid').insertRow();[...row].forEach((ch,c)=>{{
 const td=tr.insertCell(); if(ch==='#'){{td.className='block';return}}
 if(numbers[r+','+c]){{const s=document.createElement('span');s.textContent=numbers[r+','+c];td.appendChild(s)}}
 const i=document.createElement('input');i.maxLength=1;i.dataset.a=ch;i.setAttribute('aria-label','row '+(r+1)+' column '+(c+1));
 i.r=r;i.c=c;at[r+','+c]=i;
 i.oninput=()=>{{i.className='';if(i.value&&step(i,1))step(i,1).focus()}};
 i.onfocus=()=>{{if(!step(i,1)&&!step(i,-1))down=!down;i.select()}};
 i.onmousedown=()=>{{if(document.activeElement===i)down=!down}};
 i.onkeydown=e=>{{if(e.key==='Backspace'&&!i.value&&step(i,-1))step(i,-1).focus()}};
 td.appendChild(i);inputs.push(i)}})}});
function check(){{inputs.forEach(i=>i.className=i.value?(i.value.toUpperCase()===i.dataset.a?'ok':'bad'):'')}}
function reveal(){{inputs.forEach(i=>{{i.value=i.dataset.a;i.className=''}})}}
</script></body></html>
"""


def render(puzzle, synthetic=False):
    numbers = {f"{w['row'] - 1},{w['col'] - 1}": w["id"][:-1] for w in puzzle["words"]}

    def clues(direction):
        return "".join(f"<li><b>{w['id'][:-1]}</b> {html.escape(w['clue'])} ({len(w['answer'])})</li>"
                       for w in puzzle["words"] if w["direction"] == direction)

    synthetic = synthetic or any("//example.com/" in w["source"]["url"] for w in puzzle["words"])
    return PAGE.format(date=html.escape(puzzle["news_date"]), across=clues("across"), down=clues("down"),
                       rows=json.dumps(puzzle["grid"]), numbers=json.dumps(numbers),
                       banner="<p><b>Synthetic test news.</b></p>" if synthetic else "")
