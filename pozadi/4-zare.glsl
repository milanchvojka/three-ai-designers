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
 * @default 0.06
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
void main(){vec2 g=gl_FragCoord.xy,uv=g/r;float t=(cas+30.)*rychlost,pom=r.x/r.y;vec2 p=vec2(uv.x*pom,uv.y);
float a=0.,b=0.;
for(int i=0;i<3;i++){float f=float(i);
vec2 c=vec2(pom*(.70+.15*f)+.12*sin(t+f*2.),.5+.34*sin(t*.7+f*2.2+.5));
vec2 q=(p-c)*vec2(.8,1.15);a+=exp(-dot(q,q)*5.);b+=exp(-dot(q,q)*22.);}
float k=okraj(uv.x);vec3 col=mix(cA,cB,clamp(a*.95*k,0.,1.));col=mix(col,cC,clamp(b*sila*.5*k,0.,1.));col+=(h(gl_FragCoord.xy)-.5)*.018;gl_FragColor=vec4(col,1.);}