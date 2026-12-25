precision highp float;
/** @resolution */
uniform vec2 r;
/** @time */
uniform float cas;
/**
 * @label Podklad
 * @color
 * @default #17191e
 */
uniform vec3 cA;
/**
 * @label Zare
 * @color
 * @default #40132b
 */
uniform vec3 cB;
/**
 * @label Kresba
 * @color
 * @default #ff77aa
 */
uniform vec3 cC;
/**
 * @label Sila kresby
 * @default 0.8
 * @range 0, 1
 */
uniform float sila;
/**
 * @label Rychlost
 * @default 0.055
 * @range 0, 0.3
 */
uniform float rychlost;
/**
 * @label Utlumit pod textem
 * @default 1
 * @range 0, 1
 */
uniform float klid;
float h(vec2 p){return fract(sin(dot(mod(p,997.),vec2(127.1,311.7)))*43758.5453);}
float okraj(float x){return mix(1.,mix(.1,1.,smoothstep(.40,.84,x)),klid);}
void main(){vec2 g=gl_FragCoord.xy,uv=g/r;float S=min(r.y,r.x*.7);vec2 p=vec2(g.x,g.y-.55*r.y)/S;
float roz=smoothstep(.12,1.,uv.x),tt=(cas+110.)*rychlost,linky=0.,zar=0.;
for(int k=0;k<3;k++){float f=float(k)-1.;
float c=f*.36*roz+.12*sin(p.x*2.1+tt+f*.9*roz)+.045*sin(p.x*4.7-tt*1.4+f*2.*roz);
float w=(.05+.13*roz)*sin(p.x*2.4-tt*1.1+f*1.7);w=max(abs(w),.012);
float y=p.y-c;float v=y/w;float roze=2.*w*S/9.;float vzd=abs(fract(v*4.5)-.5)*roze;
linky=max(linky,(1.-smoothstep(.35,1.25,vzd))*step(abs(y),w+1.5/S)*clamp(roze/5.,.3,1.));zar+=exp(-y*y*26.);}
float k=okraj(uv.x);vec3 col=mix(cA,cB,clamp(zar*.6*k,0.,1.));col=mix(col,cC,clamp(linky*sila*k,0.,1.));col+=(h(gl_FragCoord.xy)-.5)*.018;gl_FragColor=vec4(col,1.);}