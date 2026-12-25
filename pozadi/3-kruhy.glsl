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
 * @default 0.05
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
void main(){vec2 g=gl_FragCoord.xy,uv=g/r;float t=(cas+20.)*rychlost,S=min(r.y,r.x*.6);
float linky=0.,zar=0.;
for(int i=0;i<3;i++){float a=float(i);
vec2 c=vec2(r.x-S*(.82-.35*a),r.y*.5+S*(.16*sin(a*2.4+.6)))+S*.07*vec2(sin(t+a*2.1),cos(t*.8+a*1.7));
float d=length(g-c);float R=S*.62;float m=1.-smoothstep(R*.25,R,d);
float v=abs(fract(d/13.)-.5)*13.;
linky=max(linky,(1.-smoothstep(.25,1.15,v))*m);zar+=exp(-d*d/(S*S*.12));}
float k=okraj(uv.x);vec3 col=mix(cA,cB,clamp(zar*.55*k,0.,1.));col=mix(col,cC,clamp(linky*sila*k*.85,0.,1.));col+=(h(gl_FragCoord.xy)-.5)*.018;gl_FragColor=vec4(col,1.);}