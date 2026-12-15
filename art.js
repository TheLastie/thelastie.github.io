// Procedural cover art. Actual exports and captures are shown in the case studies.
(() => {
  const {sin, cos, abs, exp, floor, PI} = Math;
  const gradient = (ctx, x, y, x1, y1, stops) => {
    const g = ctx.createLinearGradient(x,y,x1,y1);
    stops.forEach(([at,col]) => g.addColorStop(at,col));
    return g;
  };
  function hash(x,y) {
    const v = sin(x*127.1 + y*311.7 + 134.2)*43758.546;
    return v - floor(v);
  }
  function noise(x,y) {
    const x0=floor(x), y0=floor(y);
    let u=x-x0, v=y-y0;
    u=u*u*(3-2*u);
    v=v*v*(3-2*v);
    return (hash(x0,y0)*(1-u)+hash(x0+1,y0)*u)*(1-v)
         + (hash(x0,y0+1)*(1-u)+hash(x0+1,y0+1)*u)*v;
  }
  function relief(x,y) {
    const ridge = abs(y+.26*sin(x*3.2)+.18*noise(x*5,y*4));
    let z = .72*exp(-ridge*2.7-x*x*1.35) + .25*exp(-((x+.38)**2+(y-.34)**2)*7);
    for(let i=0,f=2;i<5;i++,f*=2) {
      z+= (.5-abs(noise(x*f+2,y*f)-.5))*1.28/f;
    }
    const ramp = Math.max(0, 1-x*x)*Math.max(0,1-y*y);
    return z*Math.pow(ramp,.7);
  }
  function terrain(ctx, small) {
    const N=small ? 48 : 95;
    const W=small ? 76 : 170;
    const scale=gradient(ctx,0,85,0,557,[
      [0,'#ffecbe'],[.16,'#ffa37c'],[.29,'#cfa4ff'],[.42,'#94cfff'],
      [.6,'#65ecff'],[.84,'#5385f4'],[1,'#5371ea']
    ]);
    const solid=gradient(ctx,0,100,0,535,[
      [0,'#e69a9c'],[.25,'#7762c5'],[.46,'#294499'],[.73,'#112957'],[1,'#0c193c']
    ]);
    const project=(x,y,z=0)=>[480+x*309-y*125,416+x*47+y*106-z*308];
    ctx.lineJoin='round';
    const base=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([x,y])=>project(x,y));
    for(let i=4;i>0;i--) {
      ctx.beginPath();
      for(const [x,y] of base)ctx.lineTo(x,y+i*7);
      ctx.closePath();
      ctx.fillStyle='#132858';
      ctx.fill();
      ctx.strokeStyle=i===4?'#5ea1d5':'#3e5a89';
      ctx.lineWidth=1.6;
      ctx.stroke();
    }
    let previous;
    for(let j=0;j<=N;j++) {
      const row=[];
      const y=j/N*2-1;
      for(let i=0;i<=W;i++) {
        const x=i/W*2-1;
        row.push(project(x,y,relief(x,y)));
      }
      if(previous){
        ctx.beginPath();
        for(const v of row)ctx.lineTo(...v);
        for(let i=W;i>=0;i--)ctx.lineTo(...previous[i]);
        ctx.closePath();
        ctx.fillStyle=solid;
        ctx.fill();
        ctx.beginPath();
        for(let i=0;i<=W;i+=2){ctx.moveTo(...row[i]);ctx.lineTo(...previous[i]);}
        ctx.strokeStyle='#9cd9ff60';
        ctx.lineWidth=.85;
        ctx.stroke();
      }
      ctx.beginPath();
      for(const v of row)ctx.lineTo(...v);
      ctx.strokeStyle=scale;
      ctx.lineWidth=small?1.95:j%6===0?2.3:1.15;
      ctx.stroke();
      previous=row;
    }
  }

  function lattice(ctx) {
    const pos=(x,y,z) => [485+(x-y)*35,310+(x+y)*17.5-z*37];
    const colors=[
      ['#f07241','#822b21','#4f1b1a'],['#ffb667','#f35a2b','#a6311d'],
      ['#ffe2a0','#ff964e','#d15627'],['#7682a0','#394861','#23334d']
    ];
    function cube(x,y,z,k,scale) {
      const [a,b]=pos(x,y,z);
      ctx.save();ctx.translate(a,b);ctx.scale(scale,scale);
      for(const [i,face] of [
        [[-34,0],[0,-17],[34,0],[0,17]],
        [[-34,0],[0,17],[0,54],[-34,37]],
        [[0,17],[34,0],[34,37],[0,54]]
      ].entries()) {
        ctx.beginPath();
        face.forEach(v=>ctx.lineTo(...v));ctx.closePath();
        ctx.fillStyle=colors[k][i];ctx.fill();
        ctx.lineWidth=.85;ctx.strokeStyle='#0c1527';ctx.stroke();
      }
      ctx.restore();
    }
    for(let d=-8;d<=8;d++)for(let z=-3;z<=3;z++)for(let x=-4;x<=4;x++){
      const y=d-x;
      if(abs(y)>4)continue;
      const r=hash(x+y*10,z);
      const crack=x+.34*y-.5*z+r*.9;
      if(abs(crack)<.85)continue;
      const offset=crack>0?.95:-.95;
      cube(x+offset*1.5,y-offset*.6,z+offset*.4,abs(crack)<2.1?r>.4?1:2:r>.68?0:3,.97);
    }
    for(let k=0;k<15;k++)cube((hash(k,1)-.5)*3,5+hash(k,12)*3,(hash(k,5)-.38)*6,k%3,hash(k,8)*.55+.25);
  }
  function paint(canvas){
    const small=canvas.closest('.mini')!==null;
    const ctx=canvas.getContext('2d');
    if(!ctx)return;
    const ratio=small?.55:1.65;
    canvas.width=960*ratio;
    canvas.height=620*ratio;
    ctx.scale(ratio,ratio);
    if(canvas.hasAttribute('data-terrain'))terrain(ctx,small);
    else lattice(ctx);
  }
  document.querySelectorAll('[data-terrain],[data-lattice]').forEach(paint);
})();
