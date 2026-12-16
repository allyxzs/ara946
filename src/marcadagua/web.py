"""Página-objeto: papel-moeda sob luz UV, com fio de segurança."""
PAGINA_HTML = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 946 — Marca d'Água de IA</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#17102b;color:#e9e2ff;font-family:Georgia,serif}
main{max-width:1080px;margin:0 auto;padding:34px 22px 60px}
h1{margin:0;font-size:36px}.sub{font-style:italic;color:#b7a8e0}
.aviso{font-family:ui-monospace,monospace;font-size:13px;color:#d8ccff}
.cedula{position:relative;margin-top:28px;border:3px solid #3f7d5c;background:#dce8d8;color:#1d3a2a;
 padding:30px 44px 30px 90px;overflow:hidden;transition:background .4s,color .4s}
.cedula.uv{background:#241a3d;color:#e9e2ff;border-color:#8f7fd4}
.guilloche{position:absolute;right:-70px;top:-70px;width:300px;height:300px;border-radius:50%;
 border:2px solid rgba(63,125,92,.45);box-shadow:0 0 0 18px rgba(63,125,92,.12),0 0 0 38px rgba(63,125,92,.10),0 0 0 60px rgba(63,125,92,.08)}
.fio{position:absolute;left:52px;top:0;bottom:0;width:14px;background:repeating-linear-gradient(#8a8f98 0 14px,#c8ccd4 14px 28px)}
.cedula.uv .fio{background:repeating-linear-gradient(#57d9a3 0 14px,#e9e2ff 14px 28px);box-shadow:0 0 18px #57d9a3}
.valor{font-size:64px;margin:0}.serie{font-family:ui-monospace,monospace;letter-spacing:.18em}
.marca{opacity:0;transition:opacity .4s;font-family:ui-monospace,monospace;color:#57d9a3;font-size:19px;margin-top:16px}
.cedula.uv .marca{opacity:1}
.texto{font-size:19px;line-height:1.55;max-width:640px}
button{font-family:inherit;font-size:17px;padding:11px 24px;cursor:pointer;background:#e9e2ff;color:#241a3d;border:2px solid #8f7fd4;margin:24px 8px 0 0}
#veredito{margin-top:22px;background:#100a20;border:1px solid #8f7fd4;padding:16px 20px;font-family:ui-monospace,monospace;font-size:14px;white-space:pre-wrap}
.rodape{color:#b7a8e0;font-style:italic;margin-top:26px}
</style></head><body><main>
<h1>A Cédula sob a Luz UV</h1>
<p class="sub">ARA 946 · Marca d'Água de IA — o fio de segurança só aparece quando a lâmpada acende</p>
<p class="aviso">SIMULAÇÃO ROTULADA · texto e imagem fictícios · marca de brinquedo (bits invisíveis/LSB), não detecta IA real</p>
<div class="cedula" id="cedula">
 <div class="guilloche"></div><div class="fio"></div>
 <p class="serie">SÉRIE ARA946 · Nº 000946</p>
 <p class="valor">946</p>
 <p class="texto" id="texto">O porto amanheceu calmo e a galeria abriu as portas para a mostra ficticia.</p>
 <p class="marca" id="marca">✦ MARCA UV: gerado-por-ia:ara946 ✦</p>
</div>
<button id="uv">Acender a luz UV</button>
<button id="limpar">Limpar caracteres invisíveis</button>
<div id="veredito">Carregando a demo…</div>
<p class="rodape">Limite honesto: apagar os caracteres invisíveis ou embaralhar os pixels apaga esta marca de brinquedo. Tudo roda só em 127.0.0.1:9460.</p>
</main>
<script>
let demo=null;
function mostrar(r){
  document.getElementById('veredito').textContent=
   'payload: '+r.payload+'\\ncaracteres invisíveis embutidos: '+r.caracteres_invisiveis+
   '\\ndetecção no texto marcado: '+(r.deteccao_no_marcado.detectada?'✓ '+r.deteccao_no_marcado.payload:'✗')+
   '\\ndetecção após limpeza: '+(r.deteccao_apos_limpeza.detectada?'✓':'✗ '+r.deteccao_apos_limpeza.motivo);
}
fetch('/api/demo').then(r=>r.json()).then(d=>{demo=d;mostrar(d);});
document.getElementById('uv').onclick=function(){
  const c=document.getElementById('cedula');c.classList.toggle('uv');
  this.textContent=c.classList.contains('uv')?'Apagar a luz UV':'Acender a luz UV';
};
document.getElementById('limpar').onclick=async()=>{
  const r=await fetch('/api/analisar',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({texto:demo.texto_original,payload:demo.payload})});
  const d=await r.json();mostrar(d);
  document.getElementById('marca').textContent='✦ MARCA REMOVIDA PELA LIMPEZA ✦';
};
</script></body></html>
"""
