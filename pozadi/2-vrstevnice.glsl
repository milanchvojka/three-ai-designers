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
float pole(vec2 p,float t){
vec2 q=p+.28*vec2(sin(p.y*1.7+t),cos(p.x*1.5-t*.8));
return .5*sin(q.x*2.3+t*.6)+.42*sin(q.y*2.9-t*.5+q.x*1.1)+.22*sin(q.x*4.1-q.y*3.3+t*.7);}
void main(){vec2 g=gl_FragCoord.xy,uv=g/r;float S=620.;vec2 p=g/S+vec2(.4,1.9);float t=(cas+60.)*rychlost;
float f=pole(p,t),e=1.5/S;vec2 gr=vec2(pole(p+vec2(e,0.),t)-f,pole(p+vec2(0.,e),t)-f)/1.5;
float n=9.,d=abs(fract(f*n)-.5)/max(length(gr)*n,.004);
float hl=1.-smoothstep(.3,1.2,d);float kazda=step(.5,1.-abs(mod(floor(f*n),4.)-0.)*1.);
float k=okraj(uv.x);vec3 col=mix(cA,cB,clamp((.5+f*.55)*k,0.,1.));
col=mix(col,cC,clamp(hl*sila*k*(.42+.5*kazda),0.,1.));col+=(h(gl_FragCoord.xy)-.5)*.018;gl_FragColor=vec4(col,1.);}