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
void main(){vec2 g=gl_FragCoord.xy,uv=g/r;float t=(cas+15.)*rychlost,b=16.;
vec2 i=floor(g/b),q=(fract(g/b)-.5)*b,p=(i+.5)*b/620.;
float f=.5+.5*sin(p.x*3.1+t+1.3*sin(p.y*2.3-t*.6))*cos(p.y*2.7-t*.5+.8*sin(p.x*1.9+t*.4));
f=smoothstep(.25,1.,f);float R=mix(.7,5.2,f);
float d=1.-smoothstep(R-.7,R+.7,length(q));
float k=okraj(uv.x);vec3 col=mix(cA,cB,clamp(f*.8*k,0.,1.));col=mix(col,cC,clamp(d*sila*k*(.35+.6*f),0.,1.));col+=(h(gl_FragCoord.xy)-.5)*.018;gl_FragColor=vec4(col,1.);}