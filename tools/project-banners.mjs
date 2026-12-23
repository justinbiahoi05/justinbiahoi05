// Original profile artwork. Coordinates in each scene are local to a 300 x 192 stage.
const ink = '#0B1429';
const white = '#F2F7FF';
const tint = 'url(#tint)';
const line = (d, color = 'currentColor', width = 2) =>
  `<path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linecap="round" stroke-linejoin="round"/>`;
const box = (x,y,w,h,r,fill=ink,stroke='none') =>
  `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${stroke}" stroke-width="1.6"/>`;
const dot = (x,y,r,fill='currentColor') => `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}"/>`;
const move = (values, seconds=7) =>
  `<animateTransform attributeName="transform" type="translate" values="${values}" dur="${seconds}s" repeatCount="indefinite"/>`;
const vary = (attribute, values, seconds=7) =>
  `<animate attributeName="${attribute}" values="${values}" dur="${seconds}s" repeatCount="indefinite"/>`;
const scan = (x,y,width,travel) => `<g>${move(`0 0;0 ${travel};0 0`,5)}
  ${line(`M${x} ${y}h${width}`,white,2)}
  <g opacity=".22">${line(`M${x} ${y}h${width}`,'currentColor',9)}</g></g>`;
const frame = `<g transform="translate(150 96)">
  <circle r="82" stroke="currentColor" fill="none" opacity=".16"/>
  <ellipse rx="149" ry="57" transform="rotate(-17)" stroke="currentColor" fill="none" opacity=".28"/>
  <ellipse rx="149" ry="57" transform="rotate(17)" stroke="currentColor" fill="none" opacity=".12"/>
</g>`;
const windowBar = (x,y) => dot(x,y,2.5,'#FF929B') + dot(x+9,y,2.5,'#FFD18D') + dot(x+18,y,2.5,'#75F4CE');

function remote() {
  return `${box(35,25,186,119,10,ink,'currentColor')}
    ${box(42,32,172,96,5,'url(#screen)')}${windowBar(53,42)}
    <path fill="#1E2F62" d="M42 112l44-40 27 21 30-31 71 49v17H42Z"/>
    <path fill="#131E42" d="M42 115l35-18 34 14 48-21 55 22v16H42Z"/>
    ${dot(128,136,2.5)}${line('M111 145l-3 16h40l-3-16M91 162h74')}
    <g>${move('0 0;32 -21;32 -21;7 13;0 0',8)}
      <path d="M106 65l4 25 6-7 7 10 5-4-7-10 9-3Z" fill="#F9FCFF" stroke="#223257" stroke-width="1.6"/>
    </g>
    ${box(201,58,57,111,10,ink,'currentColor')}${box(206,64,47,99,6,'url(#screen)')}
    ${line('M223 68h13M223 158h13',ink,3)}
    ${box(210,89,39,29,3,ink)}${line('M216 97h17m-17 6h26m-26 6h12',white)}
    ${dot(229,139,8)}${line('M226 139h6m-3-3v6',ink,1.6)}
    <path d="M147 102C175 102 167 70 200 70" fill="none" stroke="#E6FFFF" stroke-width="3" stroke-dasharray="3 8">
      ${vary('stroke-dashoffset','0;-44',3)}
    </path>`;
}

function recorder() {
  const wave = Array.from({length:34}, (_,i)=>{
    const h=4+Math.round(16*Math.abs(Math.sin(i*.6)*Math.cos(i*.23)));
    return line(`M${53+i*6} ${134-h/2}v${h}`,'currentColor',3);
  }).join('');
  return `${box(36,27,228,137,13,ink,'currentColor')}
    ${box(44,35,212,69,7,'url(#screen)')}
    <path d="M44 97L97 64l29 18 39-33 91 47v8H44Z" fill="#182349" opacity=".78"/>
    <path d="M141 54l25 16-25 16Z" fill="#fff"/>
    ${box(53,43,39,17,8,ink)}${dot(63,51,4,'#FF646E')}
    <g opacity=".65">${vary('opacity','.3;1;.3',3)}${line('M73 51h11',white,3)}</g>
    ${wave}${line('M51 151h197','#374567')}
    <g>${move('0 0;160 0;160 0;0 0;0 0',9)}${line('M71 110v43',white)}
      <path d="M66 109h10v6l-5 5-5-5Z" fill="#fff"/></g>`;
}

function documents() {
  const sheet=(x,y,angle,color)=>`<g transform="translate(${x} ${y}) rotate(${angle} 44 59)">
    ${box(0,0,88,118,7,'#142442',color)}${box(10,11,68,32,4,color)}
    ${line('M12 55h43m-43 11h62m-62 11h48m-48 11h54m-54 12h28',color,3)}</g>`;
  return `${sheet(53,43,-13,'#A98AFF')}${sheet(163,43,13,'#53EDD6')}
  <g>${move('0 0;0 -7;0 0',6)}
    ${box(103,28,94,130,8,white)}${box(114,40,72,37,4,'url(#screen)')}
    ${line('M116 90h39m-39 12h65m-65 11h53m-53 11h62m-62 11h26','#3C538D',3)}
    ${dot(192,138,17)}${line('M185 138l5 5 10-11',ink,3)}
  </g>`;
}

function ingredients() {
  return `${box(96,32,108,128,12,ink,'currentColor')}
    ${box(105,41,90,110,6,'url(#screen)')}
    <path d="M148 93Q114 85 124 60Q154 60 148 93M152 96Q150 66 178 68Q184 94 152 96" fill="#143950"/>
    ${line('M150 83v19','#143950',4)}
    ${line('M119 116h61m-61 10h51m-51 10h33',ink,3)}
    ${line('M72 59V35h18m120 0h18v24m0 74v24h-18m-120 0H72v-24',white,3)}
    ${scan(68,58,164,78)}`;
}

function auth() {
  return `${box(46,44,208,104,12,ink,'currentColor')}
    ${line('M65 76v-8a8 8 0 0 1 16 0v8',white,3)}${box(60,74,26,19,4,tint)}
    ${line('M101 68h77m-77 13h45','#849AD2',4)}
    <circle cx="223" cy="74" r="15" fill="none" stroke="currentColor" stroke-width="4" stroke-dasharray="70 95" transform="rotate(-90 223 74)">
      ${vary('stroke-dasharray','94 95;0 95',10)}</circle>
    ${Array.from({length:6},(_,i)=>box(60+31*i,102,25,30,4,'#243659')+dot(72+31*i,117,4,white)).join('')}`;
}

function reports() {
  return `${box(53,32,194,128,10,ink,'currentColor')}
    ${dot(79,58,12,tint)}${line('M101 53h66m-66 11h41','#A8BEE6',4)}
    ${line('M72 138h156','#455A81')}
    ${[22,37,27,45,39,56,47,65].map((h,i)=>`<g transform="translate(${74+i*20} 136) scale(1 -1)">
      <rect width="14" height="${h}" rx="4" fill="url(#tint)">${vary('height',`${h};${Math.round(h*.62)};${h}`,4+i*.4)}</rect></g>`).join('')}`;
}

function news() {
  return `${box(55,28,190,136,9,ink,'currentColor')}${windowBar(70,41)}
    ${line('M63 53h172','#354766')}
    ${[0,1,2].map(i=>`<g transform="translate(70 ${61+i*32})">
      ${box(0,0,32,24,3,tint)}${line('M44 6h97m-97 12h72','#A8BEE6',3)}</g>`).join('')}
    <g>${move('0 0;0 32;0 64;0 32;0 0',8)}
      ${box(65,57,170,32,6,'none','currentColor')}</g>`;
}

function storage() {
  return `${box(38,47,87,98,8,ink,'currentColor')}
    ${[60,86,112].map(y=>box(47,y,69,20,3,'#22395C')+dot(58,y+10,3)+line(`M71 ${y+10}h33`,white)).join('')}
    ${line('M125 94h61','#60759F',3)}
    <g>${move('0 0;42 0;42 0;0 0;0 0',6)}${box(133,90,10,9,2,tint)}</g>
    <path d="M182 133V61h32l10 12h40v60Z" fill="#2E4E89" stroke="currentColor" stroke-width="2"/>
    <path d="M182 133l10-47h82l-10 47Z" fill="${tint}"/>`;
}

function farm() {
  return `${line('M152 136V76M152 122l-27-23m27-1 29-23',white,3)}
    <path d="M152 87Q121 63 151 28Q184 60 152 87M156 103Q158 58 220 58Q211 111 156 103M146 120Q98 131 83 77Q144 76 146 120" fill="${tint}"/>
    <path d="M114 131h75l-8 35h-58Z" fill="#273E65" stroke="currentColor" stroke-width="2"/>
    ${line('M69 60V28h30m100 0h30v32m0 41v18h-30m-100 0H69v-18')}
    ${scan(77,42,144,67)}`;
}

function sorting() {
  return `${[55,124,193].map((x,i)=>`<g>
    <path d="M${x} 110h53l-7 46h-39Z" fill="#1D3356" stroke="${['#7BC9FF','currentColor','#C7A4FF'][i]}" stroke-width="2"/>
    ${line(`M${x+20} 124v18m12-18v18`,'#819ACC',3)}</g>`).join('')}
    ${line('M117 52V27h19m29 0h19v25m0 13v18h-19m-29 0h-19V65')}
    <g>${move('0 0;0 0;0 0;0 70;0 70',5)}${vary('opacity','0;1;1;0;0',5)}
      ${box(138,39,25,32,6,tint)}${box(142,32,17,7,3,white)}${line('M141 50h19m-19 9h19',ink,3)}</g>`;
}

// Order matches the public portfolio. Only the first two play on initial load.
const projects = [
  ['vnc', 'VNC Viewer', 'ANDROID', 'Remote desktop control', '#59F2EB', remote],
  ['recorder', '3HRecorder', 'ANDROID + FLUTTER', 'Screen recording and subtitles', '#FFAB88', recorder],
  ['documents', 'DocumentApp', 'FLUTTER', 'Tools and templates', '#84BDFF', documents],
  ['safebite', 'SafeBite', 'FLUTTER', 'Food label analysis', '#67F3AC', ingredients],
  ['authenticator', 'Authenticator', 'FLUTTER UI', 'PIN and account screens', '#B6AAFF', auth],
  ['reports', 'Follower Reports', 'FLUTTER UI', 'Follower activity and account lists', '#FFA5CF', reports],
  ['news', 'News Aggregator', 'JAVA WEB', 'Scheduled news collection', '#88DAFF', news],
  ['storage', 'File Storage', 'JAVA + TCP', 'Shared files and version history', '#6CF4E3', storage],
  ['farm', 'Smart Farm', 'AIoT', 'Plant disease detection', '#AAEC82', farm],
  ['trash', 'Smart Trash', 'IoT', 'Camera-assisted waste sorting', '#FFCB7D', sorting],
];

export function projectBanners() {
  return projects.map(([key, name, domain, subtitle, color, scene], index) => {
    const number = String(index + 1).padStart(2, '0');
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 128" width="840" height="128" role="img" aria-labelledby="title desc" color="${color}">
  <title id="title">${number} · ${name}</title><desc id="desc">${subtitle}</desc>
  <defs>
    <linearGradient id="tint" x2="1" y2="1"><stop stop-color="${color}"/><stop offset="1" stop-color="${color}" stop-opacity=".58"/></linearGradient>
    <linearGradient id="screen" x2=".7" y2="1"><stop stop-color="${color}"/><stop offset="1" stop-color="#4257A8"/></linearGradient>
    <radialGradient id="sky" cx=".79" cy=".47" r=".59"><stop stop-color="${color}" stop-opacity=".26"/><stop offset="1" stop-color="#253662" stop-opacity="0"/></radialGradient>
    <pattern id="dots" width="17" height="17" patternUnits="userSpaceOnUse">${dot(2,2,.85,'#B0CBFF')}</pattern>
  </defs>
  ${box(1,1,838,126,12,'#080F21','#263550')}
  ${box(2,2,836,124,11,'url(#sky)')}
  <g opacity=".23">${box(413,3,424,122,10,'url(#dots)')}</g>
  <g font-family="'Segoe UI', system-ui, sans-serif">
    ${line('M31 23h20','currentColor',4)}
    <text x="64" y="29" fill="${color}" font-size="16" font-weight="600" letter-spacing="2">${number} / ${domain}</text>
    <text x="28" y="76" fill="${white}" font-size="39" font-weight="650" letter-spacing="-1.3">${name}</text>
    <text x="31" y="108" fill="#C2D1E9" font-size="20">${subtitle}</text>
  </g>
  <g transform="translate(560 0) scale(.666667)">${frame}${scene()}</g>
</svg>`;
    return [`mission-${key}`, svg];
  });
}
