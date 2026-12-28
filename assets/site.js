const boards = {
 'IR85-R3':['Pilot IR85 R3','40 × 64 mm','Cztery emitery TSAL6100 i tranzystor AO3400A. Tę płytkę wkładasz do obudowy. Programujesz sam układ ATtiny85 w osobnej podstawce.'],
 'Flash85-A':['Sześć przewodów','48 × 38 mm','Masz już ESP32 i przewody Dupont? Podłącz sześć sygnałów do złącza J1. To najprostszy wariant, jeśli nie znasz rozstawu listew swojego modułu.'],
 'Flash85-B':['Wyjmowany DevKit','68 × 50 mm','Dwa gniazda 1×19 w rozstawie 25,4 mm. Sprawdź sygnały DevKitC na szablonie. Moduł wchodzi anteną do góry i portem USB w dół.'],
 'Flash85-C':['Wlutowany WROOM','76 × 54 mm','Własny ESP32-WROOM-32E, USB-B i CH340C. Wybierz ten wariant, jeżeli masz dostęp do lutowania rozpływowego. Do uruchomienia użyjesz BOOT i EN.']
};
const $=s=>document.querySelector(s);
function selectBoard(id){
 const [title,size,copy]=boards[id],dir='hardware/'+id+'/';
 document.querySelectorAll('#tabs button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.id===id)));
 $('#zoom').href=$('#photo').src=dir+'preview.png';
 $('#photo').alt=id+' • widok obu stron płytki';
 $('#spec').innerHTML='<div class="eyebrow">'+id+' &nbsp; / &nbsp; '+size+'</div><h3>'+title+'</h3><p>'+copy+'</p><div class="actions"><a class="primary" href="'+dir+'Gerber.zip" download="'+id+'-Gerber.zip">Gerber ↓</a><a href="'+dir+'BOM.csv" download="'+id+'-BOM.csv">Części ↓</a><a href="'+dir+id+'.kicad_pcb" download>KiCad ↓</a></div>';
 const url=window.elecrow?.[id];
 if(url && /^https:\/\/(www\.)?elecrow\.com\//i.test(url)){
  const a=document.createElement('a');a.textContent='Zobacz ofertę Elecrow ↗';a.href=url;$('#spec .actions').append(a);
 }
}
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>selectBoard(b.dataset.id));
selectBoard('IR85-R3');
const boxes=[...document.querySelectorAll('article')].map((step,i)=>{
 const label=document.createElement('label'),box=document.createElement('input');box.type='checkbox';
 try{box.checked=localStorage.getItem('ir85-r3-'+i)==='1'}catch{}
 label.append(box,'Krok '+(i+1)+' gotowy');step.append(label);box.onchange=update;return box;
});
function update(){
 const n=boxes.filter(b=>b.checked).length;$('#count').textContent=n+' / '+boxes.length;$('progress').value=n;
 try{boxes.forEach((b,i)=>localStorage.setItem('ir85-r3-'+i,b.checked?'1':'0'))}catch{}
}
$('#clear').onclick=()=>{boxes.forEach(b=>b.checked=false);update()};update();
