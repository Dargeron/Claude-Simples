(()=>{var nx=Object.defineProperty;var Fo=(i,e)=>{for(var t in e)nx(i,t,{get:e[t],enumerable:!0})};var Um=0,$u=1,Om=2;var Ca=1,Fm=2,oo=3,kn=0,pn=1,an=2,or=0,ao=1,Zu=2,Ju=3,ju=4,Ia=5;var Fi=100,km=101,Bm=102,zm=103,Hm=104,Pa=200,ar=201,Gm=202,Vm=203,La=204,Na=205,Wm=206,Xm=207,qm=208,Ym=209,Km=210,$m=211,Zm=212,Jm=213,jm=214,Zl=0,Jl=1,jl=2,Fr=3,Ql=4,ec=5,tc=6,nc=7,Qu=0,Qm=1,eg=2,ki=0,ed=1,td=2,nd=3,id=4,sd=5,rd=6,od=7,Nu="attached",tg="detached",ad=300,as=301,Ts=302,Da=303,Ua=304,Ms=1e3,jn=1001,kr=1002,Pt=1003,lo=1004;var Oa=1005;var Yt=1006,Ac=1007;var Bi=1008;var Bn=1009,ld=1010,cd=1011,co=1012,Rc=1013,gi=1014,mn=1015,Kn=1016,Cc=1017,Ic=1018,lr=1020,hd=35902,ud=35899,dd=1021,fd=1022,ti=1023,Ci=1026,zi=1027,ho=1028,Pc=1029,Es=1030,Lc=1031;var Nc=1033,Fa=33776,ka=33777,Ba=33778,za=33779,Dc=35840,Uc=35841,Oc=35842,Fc=35843,kc=36196,Bc=37492,zc=37496,Hc=37488,Gc=37489,Ha=37490,Vc=37491,Wc=37808,Xc=37809,qc=37810,Yc=37811,Kc=37812,$c=37813,Zc=37814,Jc=37815,jc=37816,Qc=37817,eh=37818,th=37819,nh=37820,ih=37821,sh=36492,rh=36494,oh=36495,ah=36283,lh=36284,Ga=36285,ch=36286;var Ws=2300,Xs=2301,Kl=2302,Du=2303,Uu=2400,Ou=2401,Fu=2402,ng=2500;var pd=0,Va=1,uo=2,ig=3200;var hh=0,sg=1,$n="",rn="srgb",fn="srgb-linear",Qo="linear",At="srgb";var $l=7680;var rg=519,og=512,ag=513,lg=514,md=515,cg=516,hg=517,gd=518,xd=519,vd=35044,_d=35048;var fo="300 es",Qn=2e3,Br=2001;function ix(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var sx={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(sx.Float16Array=Float16Array);function rx(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function zr(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function ug(){let i=zr("canvas");return i.style.display="block",i}var kp={},Hr=null;function ea(...i){let e="THREE."+i.shift();Hr?Hr("log",e,...i):console.log(e,...i)}function dg(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function Ne(...i){i=dg(i);let e="THREE."+i.shift();if(Hr)Hr("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function He(...i){i=dg(i);let e="THREE."+i.shift();if(Hr)Hr("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function ei(...i){let e=i.join(" ");e in kp||(kp[e]=!0,Ne(...i))}function fg(i,e,t){return new Promise(function(n,s){function r(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:s();break;case i.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var pg={[Zl]:Zl,[jl]:tc,[Ql]:Ql,[Fr]:ec,[Jl]:Jl,[tc]:jl,[nc]:nc,[ec]:Fr},Ii=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let s=n[e];if(s!==void 0){let r=s.indexOf(t);r!==-1&&s.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let s=n.slice(0);for(let r=0,o=s.length;r<o;r++)s[r].call(this,e);e.target=null}}},yn=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],Bp=1234567,$o=Math.PI/180,qs=180/Math.PI;function xi(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(yn[i&255]+yn[i>>8&255]+yn[i>>16&255]+yn[i>>24&255]+"-"+yn[e&255]+yn[e>>8&255]+"-"+yn[e>>16&15|64]+yn[e>>24&255]+"-"+yn[t&63|128]+yn[t>>8&255]+"-"+yn[t>>16&255]+yn[t>>24&255]+yn[n&255]+yn[n>>8&255]+yn[n>>16&255]+yn[n>>24&255]).toLowerCase()}function it(i,e,t){return Math.max(e,Math.min(t,i))}function yd(i,e){return(i%e+e)%e}function ox(i,e,t,n,s){return n+(i-e)*(s-n)/(t-e)}function ax(i,e,t){return i!==e?(t-i)/(e-i):0}function Zo(i,e,t){return(1-t)*i+t*e}function lx(i,e,t,n){return Zo(i,e,1-Math.exp(-t*n))}function cx(i,e=1){return e-Math.abs(yd(i,e*2)-e)}function hx(i,e,t){return i<=e?0:i>=t?1:(i=(i-e)/(t-e),i*i*(3-2*i))}function ux(i,e,t){return i<=e?0:i>=t?1:(i=(i-e)/(t-e),i*i*i*(i*(i*6-15)+10))}function dx(i,e){return i+Math.floor(Math.random()*(e-i+1))}function fx(i,e){return i+Math.random()*(e-i)}function px(i){return i*(.5-Math.random())}function mx(i){i!==void 0&&(Bp=i);let e=Bp+=1831565813;return e=Math.imul(e^e>>>15,e|1),e^=e+Math.imul(e^e>>>7,e|61),((e^e>>>14)>>>0)/4294967296}function gx(i){return i*$o}function xx(i){return i*qs}function vx(i){return i>0&&Number.isInteger(i)&&2**Math.round(Math.log2(i))===i}function _x(i){return Math.pow(2,Math.ceil(Math.log2(i)))}function Wa(i){return Math.pow(2,Math.floor(Math.log2(i)))}function yx(i,e,t,n,s){let r=Math.cos,o=Math.sin,l=r(t/2),a=o(t/2),c=r((e+n)/2),h=o((e+n)/2),u=r((e-n)/2),d=o((e-n)/2),f=r((n-e)/2),p=o((n-e)/2);switch(s){case"XYX":i.set(l*h,a*u,a*d,l*c);break;case"YZY":i.set(a*d,l*h,a*u,l*c);break;case"ZXZ":i.set(a*u,a*d,l*h,l*c);break;case"XZX":i.set(l*h,a*p,a*f,l*c);break;case"YXY":i.set(a*f,l*h,a*p,l*c);break;case"ZYZ":i.set(a*p,a*f,l*h,l*c);break;default:Ne("MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+s)}}function uh(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Md(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=uh(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function bd(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=uh(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var dh={DEG2RAD:$o,RAD2DEG:qs,generateUUID:xi,clamp:it,euclideanModulo:yd,mapLinear:ox,inverseLerp:ax,lerp:Zo,damp:lx,pingpong:cx,smoothstep:hx,smootherstep:ux,randInt:dx,randFloat:fx,randFloatSpread:px,seededRandom:mx,degToRad:gx,radToDeg:xx,isPowerOfTwo:vx,ceilPowerOfTwo:_x,floorPowerOfTwo:Wa,setQuaternionFromProperEuler:yx,normalize:bd,denormalize:Md},ne=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,s=e.elements;return this.x=s[0]*t+s[3]*n+s[6],this.y=s[1]*t+s[4]*n+s[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=it(this.x,e.x,t.x),this.y=it(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=it(this.x,e,t),this.y=it(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(it(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(it(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),s=Math.sin(t),r=this.x-e.x,o=this.y-e.y;return this.x=r*n-o*s+e.x,this.y=r*s+o*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},tn=class{constructor(e=0,t=0,n=0,s=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=s}static slerpFlat(e,t,n,s,r,o,l){let a=n[s+0],c=n[s+1],h=n[s+2],u=n[s+3],d=r[o+0],f=r[o+1],p=r[o+2],_=r[o+3];if(u!==_||a!==d||c!==f||h!==p){let m=a*d+c*f+h*p+u*_;m<0&&(d=-d,f=-f,p=-p,_=-_,m=-m);let g=1-l;if(m<.9995){let y=Math.acos(m),T=Math.sin(y);g=Math.sin(g*y)/T,l=Math.sin(l*y)/T,a=a*g+d*l,c=c*g+f*l,h=h*g+p*l,u=u*g+_*l}else{a=a*g+d*l,c=c*g+f*l,h=h*g+p*l,u=u*g+_*l;let y=1/Math.sqrt(a*a+c*c+h*h+u*u);a*=y,c*=y,h*=y,u*=y}}e[t]=a,e[t+1]=c,e[t+2]=h,e[t+3]=u}static multiplyQuaternionsFlat(e,t,n,s,r,o){let l=n[s],a=n[s+1],c=n[s+2],h=n[s+3],u=r[o],d=r[o+1],f=r[o+2],p=r[o+3];return e[t]=l*p+h*u+a*f-c*d,e[t+1]=a*p+h*d+c*u-l*f,e[t+2]=c*p+h*f+l*d-a*u,e[t+3]=h*p-l*u-a*d-c*f,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,s){return this._x=e,this._y=t,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,s=e._y,r=e._z,o=e._order,l=Math.cos,a=Math.sin,c=l(n/2),h=l(s/2),u=l(r/2),d=a(n/2),f=a(s/2),p=a(r/2);switch(o){case"XYZ":this._x=d*h*u+c*f*p,this._y=c*f*u-d*h*p,this._z=c*h*p+d*f*u,this._w=c*h*u-d*f*p;break;case"YXZ":this._x=d*h*u+c*f*p,this._y=c*f*u-d*h*p,this._z=c*h*p-d*f*u,this._w=c*h*u+d*f*p;break;case"ZXY":this._x=d*h*u-c*f*p,this._y=c*f*u+d*h*p,this._z=c*h*p+d*f*u,this._w=c*h*u-d*f*p;break;case"ZYX":this._x=d*h*u-c*f*p,this._y=c*f*u+d*h*p,this._z=c*h*p-d*f*u,this._w=c*h*u+d*f*p;break;case"YZX":this._x=d*h*u+c*f*p,this._y=c*f*u+d*h*p,this._z=c*h*p-d*f*u,this._w=c*h*u-d*f*p;break;case"XZY":this._x=d*h*u-c*f*p,this._y=c*f*u-d*h*p,this._z=c*h*p+d*f*u,this._w=c*h*u+d*f*p;break;default:Ne("Quaternion: .setFromEuler() encountered an unknown order: "+o)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,s=Math.sin(n);return this._x=e.x*s,this._y=e.y*s,this._z=e.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],s=t[4],r=t[8],o=t[1],l=t[5],a=t[9],c=t[2],h=t[6],u=t[10],d=n+l+u;if(d>0){let f=.5/Math.sqrt(d+1);this._w=.25/f,this._x=(h-a)*f,this._y=(r-c)*f,this._z=(o-s)*f}else if(n>l&&n>u){let f=2*Math.sqrt(1+n-l-u);this._w=(h-a)/f,this._x=.25*f,this._y=(s+o)/f,this._z=(r+c)/f}else if(l>u){let f=2*Math.sqrt(1+l-n-u);this._w=(r-c)/f,this._x=(s+o)/f,this._y=.25*f,this._z=(a+h)/f}else{let f=2*Math.sqrt(1+u-n-l);this._w=(o-s)/f,this._x=(r+c)/f,this._y=(a+h)/f,this._z=.25*f}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(it(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let s=Math.min(1,t/n);return this.slerp(e,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,s=e._y,r=e._z,o=e._w,l=t._x,a=t._y,c=t._z,h=t._w;return this._x=n*h+o*l+s*c-r*a,this._y=s*h+o*a+r*l-n*c,this._z=r*h+o*c+n*a-s*l,this._w=o*h-n*l-s*a-r*c,this._onChangeCallback(),this}slerp(e,t){let n=e._x,s=e._y,r=e._z,o=e._w,l=this.dot(e);l<0&&(n=-n,s=-s,r=-r,o=-o,l=-l);let a=1-t;if(l<.9995){let c=Math.acos(l),h=Math.sin(c);a=Math.sin(a*c)/h,t=Math.sin(t*c)/h,this._x=this._x*a+n*t,this._y=this._y*a+s*t,this._z=this._z*a+r*t,this._w=this._w*a+o*t,this._onChangeCallback()}else this._x=this._x*a+n*t,this._y=this._y*a+s*t,this._z=this._z*a+r*t,this._w=this._w*a+o*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),s=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(s*Math.sin(e),s*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},N=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(zp.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(zp.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*s,this.y=r[1]*t+r[4]*n+r[7]*s,this.z=r[2]*t+r[5]*n+r[8]*s,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=e.elements,o=1/(r[3]*t+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*s+r[12])*o,this.y=(r[1]*t+r[5]*n+r[9]*s+r[13])*o,this.z=(r[2]*t+r[6]*n+r[10]*s+r[14])*o,this}applyQuaternion(e){let t=this.x,n=this.y,s=this.z,r=e.x,o=e.y,l=e.z,a=e.w,c=2*(o*s-l*n),h=2*(l*t-r*s),u=2*(r*n-o*t);return this.x=t+a*c+o*u-l*h,this.y=n+a*h+l*c-r*u,this.z=s+a*u+r*h-o*c,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,s=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*s,this.y=r[1]*t+r[5]*n+r[9]*s,this.z=r[2]*t+r[6]*n+r[10]*s,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=it(this.x,e.x,t.x),this.y=it(this.y,e.y,t.y),this.z=it(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=it(this.x,e,t),this.y=it(this.y,e,t),this.z=it(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(it(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,s=e.y,r=e.z,o=t.x,l=t.y,a=t.z;return this.x=s*a-r*l,this.y=r*o-n*a,this.z=n*l-s*o,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return su.copy(this).projectOnVector(e),this.sub(su)}reflect(e){return this.sub(su.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(it(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,s=this.z-e.z;return t*t+n*n+s*s}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let s=Math.sin(t)*e;return this.x=s*Math.sin(n),this.y=Math.cos(t)*e,this.z=s*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),s=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=s,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},su=new N,zp=new tn,Je=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,s,r,o,l,a,c){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,o,l,a,c)}set(e,t,n,s,r,o,l,a,c){let h=this.elements;return h[0]=e,h[1]=s,h[2]=l,h[3]=t,h[4]=r,h[5]=a,h[6]=n,h[7]=o,h[8]=c,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,o=n[0],l=n[3],a=n[6],c=n[1],h=n[4],u=n[7],d=n[2],f=n[5],p=n[8],_=s[0],m=s[3],g=s[6],y=s[1],T=s[4],M=s[7],S=s[2],b=s[5],x=s[8];return r[0]=o*_+l*y+a*S,r[3]=o*m+l*T+a*b,r[6]=o*g+l*M+a*x,r[1]=c*_+h*y+u*S,r[4]=c*m+h*T+u*b,r[7]=c*g+h*M+u*x,r[2]=d*_+f*y+p*S,r[5]=d*m+f*T+p*b,r[8]=d*g+f*M+p*x,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],o=e[4],l=e[5],a=e[6],c=e[7],h=e[8];return t*o*h-t*l*c-n*r*h+n*l*a+s*r*c-s*o*a}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],o=e[4],l=e[5],a=e[6],c=e[7],h=e[8],u=h*o-l*c,d=l*a-h*r,f=c*r-o*a,p=t*u+n*d+s*f;if(p===0)return this.set(0,0,0,0,0,0,0,0,0);let _=1/p;return e[0]=u*_,e[1]=(s*c-h*n)*_,e[2]=(l*n-s*o)*_,e[3]=d*_,e[4]=(h*t-s*a)*_,e[5]=(s*r-l*t)*_,e[6]=f*_,e[7]=(n*a-c*t)*_,e[8]=(o*t-n*r)*_,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,s,r,o,l){let a=Math.cos(r),c=Math.sin(r);return this.set(n*a,n*c,-n*(a*o+c*l)+o+e,-s*c,s*a,-s*(-c*o+a*l)+l+t,0,0,1),this}scale(e,t){return ei("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(ru.makeScale(e,t)),this}rotate(e){return ei("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(ru.makeRotation(-e)),this}translate(e,t){return ei("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(ru.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<9;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},ru=new Je,Hp=new Je().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Gp=new Je().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Mx(){let i={enabled:!0,workingColorSpace:fn,spaces:{},convert:function(s,r,o){return this.enabled===!1||r===o||!r||!o||(this.spaces[r].transfer===At&&(s.r=Qi(s.r),s.g=Qi(s.g),s.b=Qi(s.b)),this.spaces[r].primaries!==this.spaces[o].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[o].fromXYZ)),this.spaces[o].transfer===At&&(s.r=Or(s.r),s.g=Or(s.g),s.b=Or(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===$n?Qo:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,o){return s.copy(this.spaces[o].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[fn]:{primaries:e,whitePoint:n,transfer:Qo,toXYZ:Hp,fromXYZ:Gp,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:rn},outputColorSpaceConfig:{drawingBufferColorSpace:rn}},[rn]:{primaries:e,whitePoint:n,transfer:At,toXYZ:Hp,fromXYZ:Gp,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:rn}}}),i}var ct=Mx();function Qi(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function Or(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var br,ic=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{br===void 0&&(br=zr("canvas")),br.width=e.width,br.height=e.height;let s=br.getContext("2d");e instanceof ImageData?s.putImageData(e,0,0):s.drawImage(e,0,0,e.width,e.height),n=br}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=zr("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let s=n.getImageData(0,0,e.width,e.height),r=s.data;for(let o=0;o<r.length;o++)r[o]=Qi(r[o]/255)*255;return n.putImageData(s,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(Qi(t[n]/255)*255):t[n]=Qi(t[n]);return{data:t,width:e.width,height:e.height}}else return Ne("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},bx=0,Gr=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:bx++}),this.uuid=xi(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let o=0,l=s.length;o<l;o++)s[o].isDataTexture?r.push(ou(s[o].image)):r.push(ou(s[o]))}else r=ou(s);n.url=r}return t||(e.images[this.uuid]=n),n}};function ou(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?ic.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(Ne("Texture: Unable to serialize Texture."),{})}var Sx=0,au=new N,on=class i extends Ii{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=jn,s=jn,r=Yt,o=Bi,l=ti,a=Bn,c=i.DEFAULT_ANISOTROPY,h=$n){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:Sx++}),this.uuid=xi(),this.name="",this.source=new Gr(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=o,this.anisotropy=c,this.format=l,this.internalFormat=null,this.type=a,this.offset=new ne(0,0),this.repeat=new ne(1,1),this.center=new ne(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Je,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(au).x}get height(){return this.source.getSize(au).y}get depth(){return this.source.getSize(au).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Ne(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Ne(`Texture.setValues(): property '${t}' does not exist.`);continue}s&&n&&s.isVector2&&n.isVector2||s&&n&&s.isVector3&&n.isVector3||s&&n&&s.isMatrix3&&n.isMatrix3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==ad)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case Ms:e.x=e.x-Math.floor(e.x);break;case jn:e.x=e.x<0?0:1;break;case kr:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case Ms:e.y=e.y-Math.floor(e.y);break;case jn:e.y=e.y<0?0:1;break;case kr:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};on.DEFAULT_IMAGE=null;on.DEFAULT_MAPPING=ad;on.DEFAULT_ANISOTROPY=1;var st=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,s=1){this.x=e,this.y=t,this.z=n,this.w=s}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,s){return this.x=e,this.y=t,this.z=n,this.w=s,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,s=this.z,r=this.w,o=e.elements;return this.x=o[0]*t+o[4]*n+o[8]*s+o[12]*r,this.y=o[1]*t+o[5]*n+o[9]*s+o[13]*r,this.z=o[2]*t+o[6]*n+o[10]*s+o[14]*r,this.w=o[3]*t+o[7]*n+o[11]*s+o[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=it(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,s,r,a=e.elements,c=a[0],h=a[4],u=a[8],d=a[1],f=a[5],p=a[9],_=a[2],m=a[6],g=a[10];if(Math.abs(h-d)<.01&&Math.abs(u-_)<.01&&Math.abs(p-m)<.01){if(Math.abs(h+d)<.1&&Math.abs(u+_)<.1&&Math.abs(p+m)<.1&&Math.abs(c+f+g-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let T=(c+1)/2,M=(f+1)/2,S=(g+1)/2,b=(h+d)/4,x=(u+_)/4,w=(p+m)/4;return T>M&&T>S?T<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(T),s=b/n,r=x/n):M>S?M<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(M),n=b/s,r=w/s):S<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(S),n=x/r,s=w/r),this.set(n,s,r,t),this}let y=Math.sqrt((m-p)*(m-p)+(u-_)*(u-_)+(d-h)*(d-h));return Math.abs(y)<.001&&(y=1),this.x=(m-p)/y,this.y=(u-_)/y,this.z=(d-h)/y,this.w=Math.acos((c+f+g-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=it(this.x,e.x,t.x),this.y=it(this.y,e.y,t.y),this.z=it(this.z,e.z,t.z),this.w=it(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=it(this.x,e,t),this.y=it(this.y,e,t),this.z=it(this.z,e,t),this.w=it(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(it(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},sc=class extends Ii{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Yt,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new st(0,0,e,t),this.scissorTest=!1,this.viewport=new st(0,0,e,t),this.textures=[];let s=n.count;for(let r=0;r<s;r++)this.textures[r]=new on({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:Yt,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let r=0,o=this.textures.length;r<o;r++){let l=this.textures[r],a=l.images?l.images[0]:l.image;a.width=e,a.height=t,a.depth=n,l.isData3DTexture!==!0&&(l.isArrayTexture=a.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=e,s.image.height=t,s.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let s=Object.assign({},e.textures[t].image);this.textures[t].source=new Gr(s)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},bn=class extends sc{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},ta=class extends on{constructor(e=null,t=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=Pt,this.minFilter=Pt,this.wrapR=jn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var rc=class extends on{constructor(e=null,t=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:s},this.magFilter=Pt,this.minFilter=Pt,this.wrapR=jn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var Ge=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,n,s,r,o,l,a,c,h,u,d,f,p,_,m){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,s,r,o,l,a,c,h,u,d,f,p,_,m)}set(e,t,n,s,r,o,l,a,c,h,u,d,f,p,_,m){let g=this.elements;return g[0]=e,g[4]=t,g[8]=n,g[12]=s,g[1]=r,g[5]=o,g[9]=l,g[13]=a,g[2]=c,g[6]=h,g[10]=u,g[14]=d,g[3]=f,g[7]=p,g[11]=_,g[15]=m,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,s=1/Sr.setFromMatrixColumn(e,0).length(),r=1/Sr.setFromMatrixColumn(e,1).length(),o=1/Sr.setFromMatrixColumn(e,2).length();return t[0]=n[0]*s,t[1]=n[1]*s,t[2]=n[2]*s,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*o,t[9]=n[9]*o,t[10]=n[10]*o,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,s=e.y,r=e.z,o=Math.cos(n),l=Math.sin(n),a=Math.cos(s),c=Math.sin(s),h=Math.cos(r),u=Math.sin(r);if(e.order==="XYZ"){let d=o*h,f=o*u,p=l*h,_=l*u;t[0]=a*h,t[4]=-a*u,t[8]=c,t[1]=f+p*c,t[5]=d-_*c,t[9]=-l*a,t[2]=_-d*c,t[6]=p+f*c,t[10]=o*a}else if(e.order==="YXZ"){let d=a*h,f=a*u,p=c*h,_=c*u;t[0]=d+_*l,t[4]=p*l-f,t[8]=o*c,t[1]=o*u,t[5]=o*h,t[9]=-l,t[2]=f*l-p,t[6]=_+d*l,t[10]=o*a}else if(e.order==="ZXY"){let d=a*h,f=a*u,p=c*h,_=c*u;t[0]=d-_*l,t[4]=-o*u,t[8]=p+f*l,t[1]=f+p*l,t[5]=o*h,t[9]=_-d*l,t[2]=-o*c,t[6]=l,t[10]=o*a}else if(e.order==="ZYX"){let d=o*h,f=o*u,p=l*h,_=l*u;t[0]=a*h,t[4]=p*c-f,t[8]=d*c+_,t[1]=a*u,t[5]=_*c+d,t[9]=f*c-p,t[2]=-c,t[6]=l*a,t[10]=o*a}else if(e.order==="YZX"){let d=o*a,f=o*c,p=l*a,_=l*c;t[0]=a*h,t[4]=_-d*u,t[8]=p*u+f,t[1]=u,t[5]=o*h,t[9]=-l*h,t[2]=-c*h,t[6]=f*u+p,t[10]=d-_*u}else if(e.order==="XZY"){let d=o*a,f=o*c,p=l*a,_=l*c;t[0]=a*h,t[4]=-u,t[8]=c*h,t[1]=d*u+_,t[5]=o*h,t[9]=f*u-p,t[2]=p*u-f,t[6]=l*h,t[10]=_*u+d}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(wx,e,Tx)}lookAt(e,t,n){let s=this.elements;return Vn.subVectors(e,t),Vn.lengthSq()===0&&(Vn.z=1),Vn.normalize(),gs.crossVectors(n,Vn),gs.lengthSq()===0&&(Math.abs(n.z)===1?Vn.x+=1e-4:Vn.z+=1e-4,Vn.normalize(),gs.crossVectors(n,Vn)),gs.normalize(),gl.crossVectors(Vn,gs),s[0]=gs.x,s[4]=gl.x,s[8]=Vn.x,s[1]=gs.y,s[5]=gl.y,s[9]=Vn.y,s[2]=gs.z,s[6]=gl.z,s[10]=Vn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,s=t.elements,r=this.elements,o=n[0],l=n[4],a=n[8],c=n[12],h=n[1],u=n[5],d=n[9],f=n[13],p=n[2],_=n[6],m=n[10],g=n[14],y=n[3],T=n[7],M=n[11],S=n[15],b=s[0],x=s[4],w=s[8],L=s[12],C=s[1],U=s[5],I=s[9],D=s[13],k=s[2],B=s[6],K=s[10],G=s[14],Q=s[3],X=s[7],ee=s[11],de=s[15];return r[0]=o*b+l*C+a*k+c*Q,r[4]=o*x+l*U+a*B+c*X,r[8]=o*w+l*I+a*K+c*ee,r[12]=o*L+l*D+a*G+c*de,r[1]=h*b+u*C+d*k+f*Q,r[5]=h*x+u*U+d*B+f*X,r[9]=h*w+u*I+d*K+f*ee,r[13]=h*L+u*D+d*G+f*de,r[2]=p*b+_*C+m*k+g*Q,r[6]=p*x+_*U+m*B+g*X,r[10]=p*w+_*I+m*K+g*ee,r[14]=p*L+_*D+m*G+g*de,r[3]=y*b+T*C+M*k+S*Q,r[7]=y*x+T*U+M*B+S*X,r[11]=y*w+T*I+M*K+S*ee,r[15]=y*L+T*D+M*G+S*de,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[12],o=e[1],l=e[5],a=e[9],c=e[13],h=e[2],u=e[6],d=e[10],f=e[14],p=e[3],_=e[7],m=e[11],g=e[15],y=a*f-c*d,T=l*f-c*u,M=l*d-a*u,S=o*f-c*h,b=o*d-a*h,x=o*u-l*h;return t*(_*y-m*T+g*M)-n*(p*y-m*S+g*b)+s*(p*T-_*S+g*x)-r*(p*M-_*b+m*x)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],s=e[8],r=e[1],o=e[5],l=e[9],a=e[2],c=e[6],h=e[10];return t*(o*h-l*c)-n*(r*h-l*a)+s*(r*c-o*a)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let s=this.elements;return e.isVector3?(s[12]=e.x,s[13]=e.y,s[14]=e.z):(s[12]=e,s[13]=t,s[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],s=e[2],r=e[3],o=e[4],l=e[5],a=e[6],c=e[7],h=e[8],u=e[9],d=e[10],f=e[11],p=e[12],_=e[13],m=e[14],g=e[15],y=t*l-n*o,T=t*a-s*o,M=t*c-r*o,S=n*a-s*l,b=n*c-r*l,x=s*c-r*a,w=h*_-u*p,L=h*m-d*p,C=h*g-f*p,U=u*m-d*_,I=u*g-f*_,D=d*g-f*m,k=y*D-T*I+M*U+S*C-b*L+x*w;if(k===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let B=1/k;return e[0]=(l*D-a*I+c*U)*B,e[1]=(s*I-n*D-r*U)*B,e[2]=(_*x-m*b+g*S)*B,e[3]=(d*b-u*x-f*S)*B,e[4]=(a*C-o*D-c*L)*B,e[5]=(t*D-s*C+r*L)*B,e[6]=(m*M-p*x-g*T)*B,e[7]=(h*x-d*M+f*T)*B,e[8]=(o*I-l*C+c*w)*B,e[9]=(n*C-t*I-r*w)*B,e[10]=(p*b-_*M+g*y)*B,e[11]=(u*M-h*b-f*y)*B,e[12]=(l*L-o*U-a*w)*B,e[13]=(t*U-n*L+s*w)*B,e[14]=(_*T-p*S-m*y)*B,e[15]=(h*S-u*T+d*y)*B,this}scale(e){let t=this.elements,n=e.x,s=e.y,r=e.z;return t[0]*=n,t[4]*=s,t[8]*=r,t[1]*=n,t[5]*=s,t[9]*=r,t[2]*=n,t[6]*=s,t[10]*=r,t[3]*=n,t[7]*=s,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],s=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,s))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),s=Math.sin(t),r=1-n,o=e.x,l=e.y,a=e.z,c=r*o,h=r*l;return this.set(c*o+n,c*l-s*a,c*a+s*l,0,c*l+s*a,h*l+n,h*a-s*o,0,c*a-s*l,h*a+s*o,r*a*a+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,s,r,o){return this.set(1,n,r,0,e,1,o,0,t,s,1,0,0,0,0,1),this}compose(e,t,n){let s=this.elements,r=t._x,o=t._y,l=t._z,a=t._w,c=r+r,h=o+o,u=l+l,d=r*c,f=r*h,p=r*u,_=o*h,m=o*u,g=l*u,y=a*c,T=a*h,M=a*u,S=n.x,b=n.y,x=n.z;return s[0]=(1-(_+g))*S,s[1]=(f+M)*S,s[2]=(p-T)*S,s[3]=0,s[4]=(f-M)*b,s[5]=(1-(d+g))*b,s[6]=(m+y)*b,s[7]=0,s[8]=(p+T)*x,s[9]=(m-y)*x,s[10]=(1-(d+_))*x,s[11]=0,s[12]=e.x,s[13]=e.y,s[14]=e.z,s[15]=1,this}decompose(e,t,n){let s=this.elements;e.x=s[12],e.y=s[13],e.z=s[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let o=Sr.set(s[0],s[1],s[2]).length(),l=Sr.set(s[4],s[5],s[6]).length(),a=Sr.set(s[8],s[9],s[10]).length();r<0&&(o=-o),hi.copy(this);let c=1/o,h=1/l,u=1/a;return hi.elements[0]*=c,hi.elements[1]*=c,hi.elements[2]*=c,hi.elements[4]*=h,hi.elements[5]*=h,hi.elements[6]*=h,hi.elements[8]*=u,hi.elements[9]*=u,hi.elements[10]*=u,t.setFromRotationMatrix(hi),n.x=o,n.y=l,n.z=a,this}makePerspective(e,t,n,s,r,o,l=Qn,a=!1){let c=this.elements,h=2*r/(t-e),u=2*r/(n-s),d=(t+e)/(t-e),f=(n+s)/(n-s),p,_;if(a)p=r/(o-r),_=o*r/(o-r);else if(l===Qn)p=-(o+r)/(o-r),_=-2*o*r/(o-r);else if(l===Br)p=-o/(o-r),_=-o*r/(o-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+l);return c[0]=h,c[4]=0,c[8]=d,c[12]=0,c[1]=0,c[5]=u,c[9]=f,c[13]=0,c[2]=0,c[6]=0,c[10]=p,c[14]=_,c[3]=0,c[7]=0,c[11]=-1,c[15]=0,this}makeOrthographic(e,t,n,s,r,o,l=Qn,a=!1){let c=this.elements,h=2/(t-e),u=2/(n-s),d=-(t+e)/(t-e),f=-(n+s)/(n-s),p,_;if(a)p=1/(o-r),_=o/(o-r);else if(l===Qn)p=-2/(o-r),_=-(o+r)/(o-r);else if(l===Br)p=-1/(o-r),_=-r/(o-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+l);return c[0]=h,c[4]=0,c[8]=0,c[12]=d,c[1]=0,c[5]=u,c[9]=0,c[13]=f,c[2]=0,c[6]=0,c[10]=p,c[14]=_,c[3]=0,c[7]=0,c[11]=0,c[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let s=0;s<16;s++)if(t[s]!==n[s])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},Sr=new N,hi=new Ge,wx=new N(0,0,0),Tx=new N(1,1,1),gs=new N,gl=new N,Vn=new N,Vp=new Ge,Wp=new tn,pi=class i{constructor(e=0,t=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=s}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,s=this._order){return this._x=e,this._y=t,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let s=e.elements,r=s[0],o=s[4],l=s[8],a=s[1],c=s[5],h=s[9],u=s[2],d=s[6],f=s[10];switch(t){case"XYZ":this._y=Math.asin(it(l,-1,1)),Math.abs(l)<.9999999?(this._x=Math.atan2(-h,f),this._z=Math.atan2(-o,r)):(this._x=Math.atan2(d,c),this._z=0);break;case"YXZ":this._x=Math.asin(-it(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(l,f),this._z=Math.atan2(a,c)):(this._y=Math.atan2(-u,r),this._z=0);break;case"ZXY":this._x=Math.asin(it(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(-u,f),this._z=Math.atan2(-o,c)):(this._y=0,this._z=Math.atan2(a,r));break;case"ZYX":this._y=Math.asin(-it(u,-1,1)),Math.abs(u)<.9999999?(this._x=Math.atan2(d,f),this._z=Math.atan2(a,r)):(this._x=0,this._z=Math.atan2(-o,c));break;case"YZX":this._z=Math.asin(it(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(-h,c),this._y=Math.atan2(-u,r)):(this._x=0,this._y=Math.atan2(l,f));break;case"XZY":this._z=Math.asin(-it(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(d,c),this._y=Math.atan2(l,r)):(this._x=Math.atan2(-h,f),this._y=0);break;default:Ne("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return Vp.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Vp,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return Wp.setFromEuler(this),this.setFromQuaternion(Wp,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};pi.DEFAULT_ORDER="XYZ";var Vr=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},Ex=0,Xp=new N,wr=new tn,Yi=new Ge,xl=new N,ko=new N,Ax=new N,Rx=new tn,qp=new N(1,0,0),Yp=new N(0,1,0),Kp=new N(0,0,1),$p={type:"added"},Cx={type:"removed"},Tr={type:"childadded",child:null},lu={type:"childremoved",child:null},cu=!0,hu=!0,$t=class i extends Ii{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Ex++}),this.uuid=xi(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new N,t=new pi,n=new tn,s=new N(1,1,1);function r(){n.setFromEuler(t,!1)}function o(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(o),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new Ge},normalMatrix:{value:new Je}}),this.matrix=new Ge,this.matrixWorld=new Ge,this.matrixAutoUpdate=cu,this.matrixWorldAutoUpdate=hu,this.matrixWorldNeedsUpdate=!1,this.layers=new Vr,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return wr.setFromAxisAngle(e,t),this.quaternion.multiply(wr),this}rotateOnWorldAxis(e,t){return wr.setFromAxisAngle(e,t),this.quaternion.premultiply(wr),this}rotateX(e){return this.rotateOnAxis(qp,e)}rotateY(e){return this.rotateOnAxis(Yp,e)}rotateZ(e){return this.rotateOnAxis(Kp,e)}translateOnAxis(e,t){return Xp.copy(e).applyQuaternion(this.quaternion),this.position.add(Xp.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(qp,e)}translateY(e){return this.translateOnAxis(Yp,e)}translateZ(e){return this.translateOnAxis(Kp,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(Yi.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?xl.copy(e):xl.set(e,t,n);let s=this.parent;this.updateWorldMatrix(!0,!1),ko.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?Yi.lookAt(ko,xl,this.up):Yi.lookAt(xl,ko,this.up),this.quaternion.setFromRotationMatrix(Yi),s&&(Yi.extractRotation(s.matrixWorld),wr.setFromRotationMatrix(Yi),this.quaternion.premultiply(wr.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(He("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent($p),Tr.child=e,this.dispatchEvent(Tr),Tr.child=null):He("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(Cx),lu.child=e,this.dispatchEvent(lu),lu.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),Yi.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),Yi.multiply(e.parent.matrixWorld)),e.applyMatrix4(Yi),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent($p),Tr.child=e,this.dispatchEvent(Tr),Tr.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,s=this.children.length;n<s;n++){let o=this.children[n].getObjectByProperty(e,t);if(o!==void 0)return o}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let s=this.children;for(let r=0,o=s.length;r<o;r++)s[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ko,e,Ax),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(ko,Rx,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,s=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*s,r[13]+=n-r[1]*t-r[5]*n-r[9]*s,r[14]+=s-r[2]*t-r[6]*n-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,s=t.length;n<s;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let s=this.parent;if(e===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let o=0,l=r.length;o<l;o++)r[o].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(l=>({...l,boundingBox:l.boundingBox?l.boundingBox.toJSON():void 0,boundingSphere:l.boundingSphere?l.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(l=>({...l})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(e),s.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(l,a){return l[a.uuid]===void 0&&(l[a.uuid]=a.toJSON(e)),a.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(e.geometries,this.geometry);let l=this.geometry.parameters;if(l!==void 0&&l.shapes!==void 0){let a=l.shapes;if(Array.isArray(a))for(let c=0,h=a.length;c<h;c++){let u=a[c];r(e.shapes,u)}else r(e.shapes,a)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let l=[];for(let a=0,c=this.material.length;a<c;a++)l.push(r(e.materials,this.material[a]));s.material=l}else s.material=r(e.materials,this.material);if(this.children.length>0){s.children=[];for(let l=0;l<this.children.length;l++)s.children.push(this.children[l].toJSON(e).object)}if(this.animations.length>0){s.animations=[];for(let l=0;l<this.animations.length;l++){let a=this.animations[l];s.animations.push(r(e.animations,a))}}if(t){let l=o(e.geometries),a=o(e.materials),c=o(e.textures),h=o(e.images),u=o(e.shapes),d=o(e.skeletons),f=o(e.animations),p=o(e.nodes);l.length>0&&(n.geometries=l),a.length>0&&(n.materials=a),c.length>0&&(n.textures=c),h.length>0&&(n.images=h),u.length>0&&(n.shapes=u),d.length>0&&(n.skeletons=d),f.length>0&&(n.animations=f),p.length>0&&(n.nodes=p)}return n.object=s,n;function o(l){let a=[];for(let c in l){let h=l[c];delete h.metadata,a.push(h)}return a}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let s=e.children[n];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return ei('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),cu}static set DEFAULT_MATRIX_AUTO_UPDATE(e){ei('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),cu=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return ei('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),hu}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){ei('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),hu=e}};$t.DEFAULT_UP=new N(0,1,0);var Ft=class extends $t{constructor(){super(),this.isGroup=!0,this.type="Group"}},Ix={type:"move"},Wr=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new Ft,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new Ft,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new N,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new N),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new Ft,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new N,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new N,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let s=null,r=null,o=null,l=this._targetRay,a=this._grip,c=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(c&&e.hand){o=!0;for(let _ of e.hand.values()){let m=t.getJointPose(_,n),g=this._getHandJoint(c,_);m!==null&&(g.matrix.fromArray(m.transform.matrix),g.matrix.decompose(g.position,g.quaternion,g.scale),g.matrixWorldNeedsUpdate=!0,g.jointRadius=m.radius),g.visible=m!==null}let h=c.joints["index-finger-tip"],u=c.joints["thumb-tip"],d=h.position.distanceTo(u.position),f=.02,p=.005;c.inputState.pinching&&d>f+p?(c.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!c.inputState.pinching&&d<=f-p&&(c.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else a!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(a.matrix.fromArray(r.transform.matrix),a.matrix.decompose(a.position,a.quaternion,a.scale),a.matrixWorldNeedsUpdate=!0,r.linearVelocity?(a.hasLinearVelocity=!0,a.linearVelocity.copy(r.linearVelocity)):a.hasLinearVelocity=!1,r.angularVelocity?(a.hasAngularVelocity=!0,a.angularVelocity.copy(r.angularVelocity)):a.hasAngularVelocity=!1,a.eventsEnabled&&a.dispatchEvent({type:"gripUpdated",data:e,target:this})));l!==null&&(s=t.getPose(e.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(l.matrix.fromArray(s.transform.matrix),l.matrix.decompose(l.position,l.quaternion,l.scale),l.matrixWorldNeedsUpdate=!0,s.linearVelocity?(l.hasLinearVelocity=!0,l.linearVelocity.copy(s.linearVelocity)):l.hasLinearVelocity=!1,s.angularVelocity?(l.hasAngularVelocity=!0,l.angularVelocity.copy(s.angularVelocity)):l.hasAngularVelocity=!1,this.dispatchEvent(Ix)))}return l!==null&&(l.visible=s!==null),a!==null&&(a.visible=r!==null),c!==null&&(c.visible=o!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new Ft;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},mg={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},ui={h:0,s:0,l:0},ks={h:0,s:0,l:0};function uu(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var Oe=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let s=e;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=rn){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,ct.colorSpaceToWorking(this,t),this}setRGB(e,t,n,s=ct.workingColorSpace){return this.r=e,this.g=t,this.b=n,ct.colorSpaceToWorking(this,s),this}setHSL(e,t,n,s=ct.workingColorSpace){if(e=yd(e,1),t=it(t,0,1),n=it(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,o=2*n-r;this.r=uu(o,r,e+1/3),this.g=uu(o,r,e),this.b=uu(o,r,e-1/3)}return ct.colorSpaceToWorking(this,s),this}setStyle(e,t=rn){function n(r){r!==void 0&&parseFloat(r)<1&&Ne("Color: Alpha component of "+e+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,o=s[1],l=s[2];switch(o){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(l))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(l))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(l))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Ne("Color: Unknown color model "+e)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=s[1],o=r.length;if(o===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(o===6)return this.setHex(parseInt(r,16),t);Ne("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=rn){let n=mg[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Ne("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=Qi(e.r),this.g=Qi(e.g),this.b=Qi(e.b),this}copyLinearToSRGB(e){return this.r=Or(e.r),this.g=Or(e.g),this.b=Or(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=rn){return ct.workingToColorSpace(Mn.copy(this),e),Math.round(it(Mn.r*255,0,255))*65536+Math.round(it(Mn.g*255,0,255))*256+Math.round(it(Mn.b*255,0,255))}getHexString(e=rn){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=ct.workingColorSpace){ct.workingToColorSpace(Mn.copy(this),t);let n=Mn.r,s=Mn.g,r=Mn.b,o=Math.max(n,s,r),l=Math.min(n,s,r),a,c,h=(l+o)/2;if(l===o)a=0,c=0;else{let u=o-l;switch(c=h<=.5?u/(o+l):u/(2-o-l),o){case n:a=(s-r)/u+(s<r?6:0);break;case s:a=(r-n)/u+2;break;case r:a=(n-s)/u+4;break}a/=6}return e.h=a,e.s=c,e.l=h,e}getRGB(e,t=ct.workingColorSpace){return ct.workingToColorSpace(Mn.copy(this),t),e.r=Mn.r,e.g=Mn.g,e.b=Mn.b,e}getStyle(e=rn){ct.workingToColorSpace(Mn.copy(this),e);let t=Mn.r,n=Mn.g,s=Mn.b;return e!==rn?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(e,t,n){return this.getHSL(ui),this.setHSL(ui.h+e,ui.s+t,ui.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(ui),e.getHSL(ks),ui.s===0&&(ui.h=ks.h),ks.s===0&&(ks.h=ui.h);let n=Zo(ui.h,ks.h,t),s=Zo(ui.s,ks.s,t),r=Zo(ui.l,ks.l,t);return this.setHSL(n,s,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,s=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*s,this.g=r[1]*t+r[4]*n+r[7]*s,this.b=r[2]*t+r[5]*n+r[8]*s,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},Mn=new Oe;Oe.NAMES=mg;var Ys=class extends $t{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new pi,this.environmentIntensity=1,this.environmentRotation=new pi,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},di=new N,Ki=new N,du=new N,$i=new N,Er=new N,Ar=new N,Zp=new N,fu=new N,pu=new N,mu=new N,gu=new st,xu=new st,vu=new st,na=class i{constructor(e=new N,t=new N,n=new N){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,s){s.subVectors(n,t),di.subVectors(e,t),s.cross(di);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(e,t,n,s,r){di.subVectors(s,t),Ki.subVectors(n,t),du.subVectors(e,t);let o=di.dot(di),l=di.dot(Ki),a=di.dot(du),c=Ki.dot(Ki),h=Ki.dot(du),u=o*c-l*l;if(u===0)return r.set(0,0,0),null;let d=1/u,f=(c*a-l*h)*d,p=(o*h-l*a)*d;return r.set(1-f-p,p,f)}static containsPoint(e,t,n,s){return this.getBarycoord(e,t,n,s,$i)===null?!1:$i.x>=0&&$i.y>=0&&$i.x+$i.y<=1}static getInterpolation(e,t,n,s,r,o,l,a){return this.getBarycoord(e,t,n,s,$i)===null?(a.x=0,a.y=0,"z"in a&&(a.z=0),"w"in a&&(a.w=0),null):(a.setScalar(0),a.addScaledVector(r,$i.x),a.addScaledVector(o,$i.y),a.addScaledVector(l,$i.z),a)}static getInterpolatedAttribute(e,t,n,s,r,o){return gu.setScalar(0),xu.setScalar(0),vu.setScalar(0),gu.fromBufferAttribute(e,t),xu.fromBufferAttribute(e,n),vu.fromBufferAttribute(e,s),o.setScalar(0),o.addScaledVector(gu,r.x),o.addScaledVector(xu,r.y),o.addScaledVector(vu,r.z),o}static isFrontFacing(e,t,n,s){return di.subVectors(n,t),Ki.subVectors(e,t),di.cross(Ki).dot(s)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,s){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[s]),this}setFromAttributeAndIndices(e,t,n,s){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,s),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return di.subVectors(this.c,this.b),Ki.subVectors(this.a,this.b),di.cross(Ki).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,s,r){return i.getInterpolation(e,this.a,this.b,this.c,t,n,s,r)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,s=this.b,r=this.c,o,l;Er.subVectors(s,n),Ar.subVectors(r,n),fu.subVectors(e,n);let a=Er.dot(fu),c=Ar.dot(fu);if(a<=0&&c<=0)return t.copy(n);pu.subVectors(e,s);let h=Er.dot(pu),u=Ar.dot(pu);if(h>=0&&u<=h)return t.copy(s);let d=a*u-h*c;if(d<=0&&a>=0&&h<=0&&a-h>0)return o=a/(a-h),t.copy(n).addScaledVector(Er,o);mu.subVectors(e,r);let f=Er.dot(mu),p=Ar.dot(mu);if(p>=0&&f<=p)return t.copy(r);let _=f*c-a*p;if(_<=0&&c>=0&&p<=0)return l=c/(c-p),t.copy(n).addScaledVector(Ar,l);let m=h*p-f*u;if(m<=0&&u-h>=0&&f-p>=0)return Zp.subVectors(r,s),l=(u-h)/(u-h+(f-p)),t.copy(s).addScaledVector(Zp,l);let g=1/(m+_+d);return o=_*g,l=d*g,t.copy(n).addScaledVector(Er,o).addScaledVector(Ar,l)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},Cn=class{constructor(e=new N(1/0,1/0,1/0),t=new N(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(fi.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(fi.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=fi.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let o=0,l=r.count;o<l;o++)e.isMesh===!0?e.getVertexPosition(o,fi):fi.fromBufferAttribute(r,o),fi.applyMatrix4(e.matrixWorld),this.expandByPoint(fi);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),vl.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),vl.copy(n.boundingBox)),vl.applyMatrix4(e.matrixWorld),this.union(vl)}let s=e.children;for(let r=0,o=s.length;r<o;r++)this.expandByObject(s[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,fi),fi.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(Bo),_l.subVectors(this.max,Bo),Rr.subVectors(e.a,Bo),Cr.subVectors(e.b,Bo),Ir.subVectors(e.c,Bo),!_u(Px,Rr,Cr,Ir,_l)))return!1;xs.subVectors(Cr,Rr),vs.subVectors(Ir,Cr),Bs.subVectors(Rr,Ir);let t=[0,-xs.z,xs.y,0,-vs.z,vs.y,0,-Bs.z,Bs.y,xs.z,0,-xs.x,vs.z,0,-vs.x,Bs.z,0,-Bs.x,-xs.y,xs.x,0,-vs.y,vs.x,0,-Bs.y,Bs.x,0];return _u(t,Rr,Cr,Ir,_l)?(yl.crossVectors(xs,vs),t=[yl.x,yl.y,yl.z],_u(t,Rr,Cr,Ir,_l)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,fi).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(fi).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(Zi[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),Zi[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),Zi[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),Zi[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),Zi[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),Zi[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),Zi[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),Zi[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(Zi),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},Zi=[new N,new N,new N,new N,new N,new N,new N,new N],fi=new N,vl=new Cn,Rr=new N,Cr=new N,Ir=new N,xs=new N,vs=new N,Bs=new N,Bo=new N,_l=new N,yl=new N,zs=new N,Px=[1,0,0,0,1,0,0,0,1];function _u(i,e,t,n,s){for(let r=0,o=i.length-3;r<=o;r+=3){zs.fromArray(i,r);let l=s.x*Math.abs(zs.x)+s.y*Math.abs(zs.y)+s.z*Math.abs(zs.z),a=e.dot(zs),c=t.dot(zs),h=n.dot(zs);if(Math.max(-Math.max(a,c,h),Math.min(a,c,h))>l)return!1}return!0}var Qt=new N,Ml=new ne,Lx=0,kt=class extends Ii{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:Lx++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=vd,this.updateRanges=[],this.gpuType=mn,this.version=0,this._normalizationScale=e!==void 0?uh(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[e+s]=t.array[n+s];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Ml.fromBufferAttribute(this,t),Ml.applyMatrix3(e),this.setXY(t,Ml.x,Ml.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.applyMatrix3(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.applyMatrix4(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.applyNormalMatrix(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Qt.fromBufferAttribute(this,t),Qt.transformDirection(e),this.setXYZ(t,Qt.x,Qt.y,Qt.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,s){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=s,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):Md(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):bd(e,this.array)}};var Ks=class extends kt{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var $s=class extends kt{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var Ze=class extends kt{constructor(e,t,n){super(new Float32Array(e),t,n)}},Nx=new Cn,zo=new N,yu=new N,Sn=class{constructor(e=new N,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):Nx.setFromPoints(e).getCenter(n);let s=0;for(let r=0,o=e.length;r<o;r++)s=Math.max(s,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(s),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;zo.subVectors(e,this.center);let t=zo.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),s=(n-this.radius)*.5;this.center.addScaledVector(zo,s/n),this.radius+=s}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(yu.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(zo.copy(e.center).add(yu)),this.expandByPoint(zo.copy(e.center).sub(yu))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},Dx=0,Jn=new Ge,Mu=new $t,Pr=new N,Wn=new Cn,Ho=new Cn,Ei=new N,bl=new N,Sl=new N,Lt=class i extends Ii{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:Dx++}),this.uuid=xi(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(ix(e)?$s:Ks)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Je().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(e),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return Jn.makeRotationFromQuaternion(e),this.applyMatrix4(Jn),this}rotateX(e){return Jn.makeRotationX(e),this.applyMatrix4(Jn),this}rotateY(e){return Jn.makeRotationY(e),this.applyMatrix4(Jn),this}rotateZ(e){return Jn.makeRotationZ(e),this.applyMatrix4(Jn),this}translate(e,t,n){return Jn.makeTranslation(e,t,n),this.applyMatrix4(Jn),this}scale(e,t,n){return Jn.makeScale(e,t,n),this.applyMatrix4(Jn),this}lookAt(e){return Mu.lookAt(e),Mu.updateMatrix(),this.applyMatrix4(Mu.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Pr).negate(),this.translate(Pr.x,Pr.y,Pr.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let s=0,r=e.length;s<r;s++){let o=e[s];n.push(o.x,o.y,o.z||0)}this.setAttribute("position",new Ze(n,3))}else{let n=Math.min(e.length,t.count);for(let s=0;s<n;s++){let r=e[s];t.setXYZ(s,r.x,r.y,r.z||0)}e.length>t.count&&Ne("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new Cn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){He("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new N(-1/0,-1/0,-1/0),new N(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,s=t.length;n<s;n++){let r=t[n];Wn.setFromBufferAttribute(r),this.morphTargetsRelative?(bl.addVectors(this.boundingBox.min,Wn.min),Sl.addVectors(this.boundingBox.max,Wn.max),this.boundingBox.expandByPoint(bl),this.boundingBox.expandByPoint(Sl)):(this.boundingBox.expandByPoint(Wn.min),this.boundingBox.expandByPoint(Wn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&He('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new Sn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){He("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new N,1/0);return}if(e){let n=this.boundingSphere.center;if(Wn.setFromBufferAttribute(e),t)for(let r=0,o=t.length;r<o;r++){let l=t[r];Ho.setFromBufferAttribute(l),this.morphTargetsRelative?(bl.addVectors(Wn.min,Ho.min),Sl.addVectors(Wn.max,Ho.max),Wn.expandByPoint(bl),Wn.expandByPoint(Sl)):(Wn.expandByPoint(Ho.min),Wn.expandByPoint(Ho.max))}Wn.getCenter(n);let s=0;for(let r=0,o=e.count;r<o;r++)Ei.fromBufferAttribute(e,r),s=Math.max(s,n.distanceToSquared(Ei));if(t)for(let r=0,o=t.length;r<o;r++){let l=t[r],a=this.morphTargetsRelative;for(let c=0,h=l.count;c<h;c++)Ei.fromBufferAttribute(l,c),a&&(Pr.fromBufferAttribute(e,c),Ei.add(Pr)),s=Math.max(s,n.distanceToSquared(Ei))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&He('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){He("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,s=t.normal,r=t.uv,o=this.getAttribute("tangent");(o===void 0||o.count!==n.count)&&(o=new kt(new Float32Array(4*n.count),4),this.setAttribute("tangent",o));let l=[],a=[],c=new Uint8Array(n.count);for(let L=0;L<n.count;L++)l[L]=new N,a[L]=new N;let h=new N,u=new N,d=new N,f=new ne,p=new ne,_=new ne,m=new N,g=new N;function y(L,C,U){c[L]=c[C]=c[U]=1,h.fromBufferAttribute(n,L),u.fromBufferAttribute(n,C),d.fromBufferAttribute(n,U),f.fromBufferAttribute(r,L),p.fromBufferAttribute(r,C),_.fromBufferAttribute(r,U),u.sub(h),d.sub(h),p.sub(f),_.sub(f);let I=1/(p.x*_.y-_.x*p.y);isFinite(I)&&(m.copy(u).multiplyScalar(_.y).addScaledVector(d,-p.y).multiplyScalar(I),g.copy(d).multiplyScalar(p.x).addScaledVector(u,-_.x).multiplyScalar(I),l[L].add(m),l[C].add(m),l[U].add(m),a[L].add(g),a[C].add(g),a[U].add(g))}let T=this.groups;T.length===0&&(T=[{start:0,count:e.count}]);for(let L=0,C=T.length;L<C;++L){let U=T[L],I=U.start,D=U.count;for(let k=I,B=Math.min(e.count,I+D);k<B;k+=3)y(e.getX(k+0),e.getX(k+1),e.getX(k+2))}let M=new N,S=new N,b=new N,x=new N;function w(L){b.fromBufferAttribute(s,L),x.copy(b);let C=l[L];M.copy(C),M.sub(b.multiplyScalar(b.dot(C))).normalize(),M.lengthSq()===0&&(Math.abs(x.x)<.9?M.set(1,0,0):M.set(0,1,0),M.crossVectors(x,M).normalize()),S.crossVectors(x,C);let I=S.dot(a[L])<0?-1:1;o.setXYZW(L,M.x,M.y,M.z,I)}for(let L=0,C=n.count;L<C;++L)c[L]&&w(L);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new kt(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let d=0,f=n.count;d<f;d++)n.setXYZ(d,0,0,0);let s=new N,r=new N,o=new N,l=new N,a=new N,c=new N,h=new N,u=new N;if(e)for(let d=0,f=e.count;d<f;d+=3){let p=e.getX(d+0),_=e.getX(d+1),m=e.getX(d+2);s.fromBufferAttribute(t,p),r.fromBufferAttribute(t,_),o.fromBufferAttribute(t,m),h.subVectors(o,r),u.subVectors(s,r),h.cross(u),l.fromBufferAttribute(n,p),a.fromBufferAttribute(n,_),c.fromBufferAttribute(n,m),l.add(h),a.add(h),c.add(h),n.setXYZ(p,l.x,l.y,l.z),n.setXYZ(_,a.x,a.y,a.z),n.setXYZ(m,c.x,c.y,c.z)}else for(let d=0,f=t.count;d<f;d+=3)s.fromBufferAttribute(t,d+0),r.fromBufferAttribute(t,d+1),o.fromBufferAttribute(t,d+2),h.subVectors(o,r),u.subVectors(s,r),h.cross(u),n.setXYZ(d+0,h.x,h.y,h.z),n.setXYZ(d+1,h.x,h.y,h.z),n.setXYZ(d+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)Ei.fromBufferAttribute(e,t),Ei.normalize(),e.setXYZ(t,Ei.x,Ei.y,Ei.z)}toNonIndexed(){function e(l,a){let c=l.array,h=l.itemSize,u=l.normalized,d=new c.constructor(a.length*h),f=0,p=0;for(let _=0,m=a.length;_<m;_++){l.isInterleavedBufferAttribute?f=a[_]*l.data.stride+l.offset:f=a[_]*h;for(let g=0;g<h;g++)d[p++]=c[f++]}return new kt(d,h,u)}if(this.index===null)return Ne("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,s=this.attributes;for(let l in s){let a=s[l],c=e(a,n);t.setAttribute(l,c)}let r=this.morphAttributes;for(let l in r){let a=[],c=r[l];for(let h=0,u=c.length;h<u;h++){let d=c[h],f=e(d,n);a.push(f)}t.morphAttributes[l]=a}t.morphTargetsRelative=this.morphTargetsRelative;let o=this.groups;for(let l=0,a=o.length;l<a;l++){let c=o[l];t.addGroup(c.start,c.count,c.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let a=this.parameters;for(let c in a)a[c]!==void 0&&(e[c]=a[c]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let a in n){let c=n[a];e.data.attributes[a]=c.toJSON(e.data)}let s={},r=!1;for(let a in this.morphAttributes){let c=this.morphAttributes[a],h=[];for(let u=0,d=c.length;u<d;u++){let f=c[u];h.push(f.toJSON(e.data))}h.length>0&&(s[a]=h,r=!0)}r&&(e.data.morphAttributes=s,e.data.morphTargetsRelative=this.morphTargetsRelative);let o=this.groups;o.length>0&&(e.data.groups=JSON.parse(JSON.stringify(o)));let l=this.boundingSphere;return l!==null&&(e.data.boundingSphere=l.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let s=e.attributes;for(let c in s){let h=s[c];this.setAttribute(c,h.clone(t))}let r=e.morphAttributes;for(let c in r){let h=[],u=r[c];for(let d=0,f=u.length;d<f;d++)h.push(u[d].clone(t));this.morphAttributes[c]=h}this.morphTargetsRelative=e.morphTargetsRelative;let o=e.groups;for(let c=0,h=o.length;c<h;c++){let u=o[c];this.addGroup(u.start,u.count,u.materialIndex)}let l=e.boundingBox;l!==null&&(this.boundingBox=l.clone());let a=e.boundingSphere;return a!==null&&(this.boundingSphere=a.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},Xr=class{constructor(e,t){this.isInterleavedBuffer=!0,this.array=e,this.stride=t,this.count=e!==void 0?e.length/t:0,this.usage=vd,this.updateRanges=[],this.version=0,this.uuid=xi()}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.array=new e.array.constructor(e.array),this.count=e.count,this.stride=e.stride,this.usage=e.usage,this}copyAt(e,t,n){e*=this.stride,n*=t.stride;for(let s=0,r=this.stride;s<r;s++)this.array[e+s]=t.array[n+s];return this}set(e,t=0){return this.array.set(e,t),this}clone(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=Jp(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=this.array.slice(0).buffer);let n=new this.array.constructor(e.arrayBuffers[t]),s=new this.constructor(n,this.stride);return s.setUsage(this.usage),s}onUpload(e){return this.onUploadCallback=e,this}toJSON(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=Jp(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=Array.from(new Uint32Array(this.array.slice(0).buffer)));let n={uuid:this.uuid,buffer:t,type:this.array.constructor.name,stride:this.stride};return n.usage=this.usage,n}};function Jp(i){return i.buffer._uuid===void 0&&(i.buffer._uuid=xi()),i.byteOffset===0&&i.byteLength===i.buffer.byteLength?i.buffer._uuid:i.buffer._uuid+":"+i.byteOffset+":"+i.byteLength}var Rn=new N,qr=class i{constructor(e,t,n,s=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=e,this.itemSize=t,this.offset=n,this.normalized=s,this._normalizationScale=e!==void 0?uh(e.array):void 0}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(e){this.data.needsUpdate=e}applyMatrix4(e){for(let t=0,n=this.data.count;t<n;t++)Rn.fromBufferAttribute(this,t),Rn.applyMatrix4(e),this.setXYZ(t,Rn.x,Rn.y,Rn.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)Rn.fromBufferAttribute(this,t),Rn.applyNormalMatrix(e),this.setXYZ(t,Rn.x,Rn.y,Rn.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)Rn.fromBufferAttribute(this,t),Rn.transformDirection(e),this.setXYZ(t,Rn.x,Rn.y,Rn.z);return this}getComponent(e,t){let n=this.array[e*this.data.stride+this.offset+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.data.array[e*this.data.stride+this.offset+t]=n,this}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset]=t,this}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+1]=t,this}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+2]=t,this}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+3]=t,this}getX(e){let t=this.data.array[e*this.data.stride+this.offset];return this.normalized&&(t=this._denormalize(t)),t}getY(e){let t=this.data.array[e*this.data.stride+this.offset+1];return this.normalized&&(t=this._denormalize(t)),t}getZ(e){let t=this.data.array[e*this.data.stride+this.offset+2];return this.normalized&&(t=this._denormalize(t)),t}getW(e){let t=this.data.array[e*this.data.stride+this.offset+3];return this.normalized&&(t=this._denormalize(t)),t}setXY(e,t,n){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.data.array[e+0]=t,this.data.array[e+1]=n,this}setXYZ(e,t,n,s){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=s,this}setXYZW(e,t,n,s,r){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=s,this.data.array[e+3]=r,this}clone(e){if(e===void 0){ea("InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let s=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[s+r])}return new kt(new this.array.constructor(t),this.itemSize,this.normalized)}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.clone(e)),new i(e.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(e){if(e===void 0){ea("InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let s=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[s+r])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:t,normalized:this.normalized}}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.toJSON(e)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):Md(e,this.data.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):bd(e,this.data.array)}},bu=new N,Ux=new N,Ox=new Je,Xn=class{constructor(e=new N(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,s){return this.normal.set(e,t,n),this.constant=s,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let s=bu.subVectors(n,t).cross(Ux.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(s,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let s=e.delta(bu),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let o=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(o<0||o>1)?null:t.copy(e.start).addScaledVector(s,o)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||Ox.getNormalMatrix(e),s=this.coplanarPoint(bu).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},Fx=0,Un=class extends Ii{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:Fx++}),this.uuid=xi(),this.name="",this.type="Material",this.blending=ao,this.side=kn,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=La,this.blendDst=Na,this.blendEquation=Fi,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Oe(0,0,0),this.blendAlpha=0,this.depthFunc=Fr,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=rg,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=$l,this.stencilZFail=$l,this.stencilZPass=$l,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Ne(`Material: parameter '${t}' has value of undefined.`);continue}let s=this[t];if(s===void 0){Ne(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector2&&n&&n.isVector2||s&&s.isEuler&&n&&n.isEuler||s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let o=[];for(let l in r){let a=r[l];delete a.metadata,o.push(a)}return o}if(t){let r=s(e.textures),o=s(e.images);r.length>0&&(n.textures=r),o.length>0&&(n.images=o)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Oe().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new Xn().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new ne().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new ne().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let s=t.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var Ji=new N,Su=new N,wl=new N,Tl=new N,bs=class{constructor(e=new N,t=new N(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,Ji)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=Ji.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(Ji.copy(this.origin).addScaledVector(this.direction,t),Ji.distanceToSquared(e))}distanceSqToSegment(e,t,n,s){Su.copy(e).add(t).multiplyScalar(.5),wl.copy(t).sub(e).normalize(),Tl.copy(this.origin).sub(Su);let r=e.distanceTo(t)*.5,o=-this.direction.dot(wl),l=Tl.dot(this.direction),a=-Tl.dot(wl),c=Tl.lengthSq(),h=Math.abs(1-o*o),u,d,f,p;if(h>0)if(u=o*a-l,d=o*l-a,p=r*h,u>=0)if(d>=-p)if(d<=p){let _=1/h;u*=_,d*=_,f=u*(u+o*d+2*l)+d*(o*u+d+2*a)+c}else d=r,u=Math.max(0,-(o*d+l)),f=-u*u+d*(d+2*a)+c;else d=-r,u=Math.max(0,-(o*d+l)),f=-u*u+d*(d+2*a)+c;else d<=-p?(u=Math.max(0,-(-o*r+l)),d=u>0?-r:Math.min(Math.max(-r,-a),r),f=-u*u+d*(d+2*a)+c):d<=p?(u=0,d=Math.min(Math.max(-r,-a),r),f=d*(d+2*a)+c):(u=Math.max(0,-(o*r+l)),d=u>0?r:Math.min(Math.max(-r,-a),r),f=-u*u+d*(d+2*a)+c);else d=o>0?-r:r,u=Math.max(0,-(o*d+l)),f=-u*u+d*(d+2*a)+c;return n&&n.copy(this.origin).addScaledVector(this.direction,u),s&&s.copy(Su).addScaledVector(wl,d),f}intersectSphere(e,t){if(e.radius<0)return null;Ji.subVectors(e.center,this.origin);let n=Ji.dot(this.direction),s=Ji.dot(Ji)-n*n,r=e.radius*e.radius;if(s>r)return null;let o=Math.sqrt(r-s),l=n-o,a=n+o;return a<0?null:l<0?this.at(a,t):this.at(l,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,s,r,o,l,a,c=1/this.direction.x,h=1/this.direction.y,u=1/this.direction.z,d=this.origin;return c>=0?(n=(e.min.x-d.x)*c,s=(e.max.x-d.x)*c):(n=(e.max.x-d.x)*c,s=(e.min.x-d.x)*c),h>=0?(r=(e.min.y-d.y)*h,o=(e.max.y-d.y)*h):(r=(e.max.y-d.y)*h,o=(e.min.y-d.y)*h),n>o||r>s||((r>n||isNaN(n))&&(n=r),(o<s||isNaN(s))&&(s=o),u>=0?(l=(e.min.z-d.z)*u,a=(e.max.z-d.z)*u):(l=(e.max.z-d.z)*u,a=(e.min.z-d.z)*u),n>a||l>s)||((l>n||n!==n)&&(n=l),(a<s||s!==s)&&(s=a),s<0)?null:this.at(n>=0?n:s,t)}intersectsBox(e){return this.intersectBox(e,Ji)!==null}intersectTriangle(e,t,n,s,r){let o=this.origin,l=this.direction,a=l.x,c=l.y,h=l.z,u=e.x-o.x,d=e.y-o.y,f=e.z-o.z,p=t.x-o.x,_=t.y-o.y,m=t.z-o.z,g=n.x-o.x,y=n.y-o.y,T=n.z-o.z,M=Math.abs(a),S=Math.abs(c),b=Math.abs(h),x,w,L,C,U,I,D,k,B,K,G,Q;if(M>=S&&M>=b?(L=a,I=u,B=p,Q=g,a>=0?(x=c,w=h,C=d,U=f,D=_,k=m,K=y,G=T):(x=h,w=c,C=f,U=d,D=m,k=_,K=T,G=y)):S>=b?(L=c,I=d,B=_,Q=y,c>=0?(x=h,w=a,C=f,U=u,D=m,k=p,K=T,G=g):(x=a,w=h,C=u,U=f,D=p,k=m,K=g,G=T)):(L=h,I=f,B=m,Q=T,h>=0?(x=a,w=c,C=u,U=d,D=p,k=_,K=g,G=y):(x=c,w=a,C=d,U=u,D=_,k=p,K=y,G=g)),L===0)return null;let X=x/L,ee=w/L,de=1/L,Te=C-X*I,je=U-ee*I,$=D-X*B,ve=k-ee*B,Ae=K-X*Q,Fe=G-ee*Q,_e=Ae*ve-Fe*$,ke=Te*Fe-je*Ae,Bt=$*je-ve*Te;if(s){if(_e<0||ke<0||Bt<0)return null}else if((_e<0||ke<0||Bt<0)&&(_e>0||ke>0||Bt>0))return null;let Be=_e+ke+Bt;if(Be===0)return null;let lt=de*(_e*I+ke*B+Bt*Q);return(Be>0?lt<0:lt>0)?null:this.at(lt/Be,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Pi=class extends Un{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Oe(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new pi,this.combine=Qu,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},jp=new Ge,Hs=new bs,El=new Sn,Qp=new N,Al=new N,Rl=new N,Cl=new N,em=new N,tm=new N,nm=new N,Il=new ne,Pl=new ne,Ll=new ne,wu=new st,Nl=new st,im=new N,Dl=new N,tt=class extends $t{constructor(e=new Lt,t=new Pi){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=s.length;r<o;r++){let l=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[l]=r}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let s=this.geometry,r=s.attributes[e],o=s.morphAttributes[e],l=s.morphTargetsRelative;n.fromBufferAttribute(r,t);let a=this.morphTargetInfluences;if(o&&a){Nl.setScalar(0);for(let c=0,h=o.length;c<h;c++){let u=a[c];u!==0&&(wu.fromBufferAttribute(o[c],t),l?Nl.addScaledVector(wu,u):Nl.addScaledVector(wu.sub(n),u))}n.add(Nl)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),El.copy(n.boundingSphere),El.applyMatrix4(r),Hs.copy(e.ray).recast(e.near),!(El.containsPoint(Hs.origin)===!1&&(Hs.intersectSphere(El,Qp)===null||Hs.origin.distanceToSquared(Qp)>(e.far-e.near)**2))&&(jp.copy(r).invert(),Hs.copy(e.ray).applyMatrix4(jp),!(n.boundingBox!==null&&Hs.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,Hs)))}_computeIntersections(e,t,n){let s,r=this.geometry,o=this.material,l=r.index,a=r.attributes.position,c=r.attributes.uv,h=r.attributes.uv1,u=r.attributes.normal,d=r.groups,f=r.drawRange;if(l!==null)if(Array.isArray(o))for(let p=0,_=d.length;p<_;p++){let m=d[p],g=o[m.materialIndex],y=Math.max(m.start,f.start),T=Math.min(l.count,Math.min(m.start+m.count,f.start+f.count));for(let M=y,S=T;M<S;M+=3){let b=l.getX(M),x=l.getX(M+1),w=l.getX(M+2);s=Ul(this,g,e,n,c,h,u,b,x,w),s&&(s.faceIndex=Math.floor(M/3),s.face.materialIndex=m.materialIndex,t.push(s))}}else{let p=Math.max(0,f.start),_=Math.min(l.count,f.start+f.count);for(let m=p,g=_;m<g;m+=3){let y=l.getX(m),T=l.getX(m+1),M=l.getX(m+2);s=Ul(this,o,e,n,c,h,u,y,T,M),s&&(s.faceIndex=Math.floor(m/3),t.push(s))}}else if(a!==void 0)if(Array.isArray(o))for(let p=0,_=d.length;p<_;p++){let m=d[p],g=o[m.materialIndex],y=Math.max(m.start,f.start),T=Math.min(a.count,Math.min(m.start+m.count,f.start+f.count));for(let M=y,S=T;M<S;M+=3){let b=M,x=M+1,w=M+2;s=Ul(this,g,e,n,c,h,u,b,x,w),s&&(s.faceIndex=Math.floor(M/3),s.face.materialIndex=m.materialIndex,t.push(s))}}else{let p=Math.max(0,f.start),_=Math.min(a.count,f.start+f.count);for(let m=p,g=_;m<g;m+=3){let y=m,T=m+1,M=m+2;s=Ul(this,o,e,n,c,h,u,y,T,M),s&&(s.faceIndex=Math.floor(m/3),t.push(s))}}}};function kx(i,e,t,n,s,r,o,l){let a;if(e.side===pn?a=n.intersectTriangle(o,r,s,!0,l):a=n.intersectTriangle(s,r,o,e.side===kn,l),a===null)return null;Dl.copy(l),Dl.applyMatrix4(i.matrixWorld);let c=t.ray.origin.distanceTo(Dl);return c<t.near||c>t.far?null:{distance:c,point:Dl.clone(),object:i}}function Ul(i,e,t,n,s,r,o,l,a,c){i.getVertexAttribute("position",l,Al),i.getVertexAttribute("position",a,Rl),i.getVertexAttribute("position",c,Cl);let h=kx(i,e,t,n,Al,Rl,Cl,im);if(h){let u=new N;na.getBarycoord(im,Al,Rl,Cl,u),s&&(i.getVertexAttribute("uv",l,Il),i.getVertexAttribute("uv",a,Pl),i.getVertexAttribute("uv",c,Ll),h.uv=new ne().addScaledVector(Il,u.x).addScaledVector(Pl,u.y).addScaledVector(Ll,u.z)),r&&(i.getVertexAttribute("uv1",l,Il),i.getVertexAttribute("uv1",a,Pl),i.getVertexAttribute("uv1",c,Ll),h.uv1=new ne().addScaledVector(Il,u.x).addScaledVector(Pl,u.y).addScaledVector(Ll,u.z)),o&&(i.getVertexAttribute("normal",l,em),i.getVertexAttribute("normal",a,tm),i.getVertexAttribute("normal",c,nm),h.normal=new N().addScaledVector(em,u.x).addScaledVector(tm,u.y).addScaledVector(nm,u.z),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let d={a:l,b:a,c,normal:new N,materialIndex:0};na.getNormal(Al,Rl,Cl,d.normal),h.face=d,h.barycoord=u}return h}var Go=new st,sm=new st,rm=new st,om=new st,Vo=new st,Ol=new N,Tu=new Sn,am=new Ge,Eu=new bs,ia=class extends tt{constructor(e,t){super(e,t),this.isSkinnedMesh=!0,this.type="SkinnedMesh",this.bindMode=Nu,this.bindMatrix=new Ge,this.bindMatrixInverse=new Ge,this.boundingBox=null,this.boundingSphere=null}computeBoundingBox(){let e=this.geometry;this.boundingBox===null&&(this.boundingBox=new Cn),this.boundingBox.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,Ol),this.boundingBox.expandByPoint(Ol)}computeBoundingSphere(){let e=this.geometry;this.boundingSphere===null&&(this.boundingSphere=new Sn),this.boundingSphere.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,Ol),this.boundingSphere.expandByPoint(Ol)}copy(e,t){return super.copy(e,t),this.bindMode=e.bindMode,this.bindMatrix.copy(e.bindMatrix),this.bindMatrixInverse.copy(e.bindMatrixInverse),this.skeleton=e.skeleton,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}raycast(e,t){let n=this.material,s=this.matrixWorld;n!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Tu.copy(this.boundingSphere),Tu.applyMatrix4(s),e.ray.intersectsSphere(Tu)!==!1&&(am.copy(s).invert(),Eu.copy(e.ray).applyMatrix4(am),!(this.boundingBox!==null&&Eu.intersectsBox(this.boundingBox)===!1)&&this._computeIntersections(e,t,Eu)))}getVertexAttribute(e,t,n){return super.getVertexAttribute(e,t,n),e==="position"?this.applyBoneTransform(t,n):(e==="normal"||e==="tangent")&&(Vo.set(n.x,n.y,n.z,0),this.applyBoneTransform(t,Vo),n.x=Vo.x,n.y=Vo.y,n.z=Vo.z),n}bind(e,t){this.skeleton=e,t===void 0&&(this.updateMatrixWorld(!0),this.skeleton.calculateInverses(),t=this.matrixWorld),this.bindMatrix.copy(t),this.bindMatrixInverse.copy(t).invert()}pose(){this.skeleton.pose()}normalizeSkinWeights(){let e=new st,t=this.geometry.attributes.skinWeight;for(let n=0,s=t.count;n<s;n++){e.fromBufferAttribute(t,n);let r=1/e.manhattanLength();r!==1/0?e.multiplyScalar(r):e.set(1,0,0,0),t.setXYZW(n,e.x,e.y,e.z,e.w)}}updateMatrixWorld(e){super.updateMatrixWorld(e),this.bindMode===Nu?this.bindMatrixInverse.copy(this.matrixWorld).invert():this.bindMode===tg?this.bindMatrixInverse.copy(this.bindMatrix).invert():Ne("SkinnedMesh: Unrecognized bindMode: "+this.bindMode)}applyBoneTransform(e,t){let n=this.skeleton,s=this.geometry;sm.fromBufferAttribute(s.attributes.skinIndex,e),rm.fromBufferAttribute(s.attributes.skinWeight,e),t.isVector4?(Go.copy(t),t.set(0,0,0,0)):(Go.set(t.x,t.y,t.z,1),t.set(0,0,0)),Go.applyMatrix4(this.bindMatrix);for(let r=0;r<4;r++){let o=rm.getComponent(r);if(o!==0){let l=sm.getComponent(r);om.copy(Go).applyMatrix4(n.boneInverses[l]).applyMatrix4(n.bones[l].matrixWorld),t.addScaledVector(om,o)}}return t.isVector4&&(t.w=Go.w),t.applyMatrix4(this.bindMatrixInverse)}},Yr=class extends $t{constructor(){super(),this.isBone=!0,this.type="Bone"}},Kr=class extends on{constructor(e=null,t=1,n=1,s,r,o,l,a,c=Pt,h=Pt,u,d){super(null,o,l,a,c,h,s,r,u,d),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},lm=new Ge,Bx=new Ge,sa=class i{constructor(e=[],t=[]){this.uuid=xi(),this.bones=e.slice(0),this.boneInverses=t,this.boneMatrices=null,this.previousBoneMatrices=null,this.boneTexture=null,this.previousBoneTexture=null,this.init()}init(){let e=this.bones,t=this.boneInverses;if(this.boneMatrices=new Float32Array(e.length*16),t.length===0)this.calculateInverses();else if(e.length!==t.length){Ne("Skeleton: Number of inverse bone matrices does not match amount of bones."),this.boneInverses=[];for(let n=0,s=this.bones.length;n<s;n++)this.boneInverses.push(new Ge)}}calculateInverses(){this.boneInverses.length=0;for(let e=0,t=this.bones.length;e<t;e++){let n=new Ge;this.bones[e]&&n.copy(this.bones[e].matrixWorld).invert(),this.boneInverses.push(n)}}pose(){for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&n.matrixWorld.copy(this.boneInverses[e]).invert()}for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&(n.parent&&n.parent.isBone?(n.matrix.copy(n.parent.matrixWorld).invert(),n.matrix.multiply(n.matrixWorld)):n.matrix.copy(n.matrixWorld),n.matrix.decompose(n.position,n.quaternion,n.scale))}}update(){let e=this.bones,t=this.boneInverses,n=this.boneMatrices,s=this.boneTexture;for(let r=0,o=e.length;r<o;r++){let l=e[r]?e[r].matrixWorld:Bx;lm.multiplyMatrices(l,t[r]),lm.toArray(n,r*16)}s!==null&&(s.needsUpdate=!0)}clone(){return new i(this.bones,this.boneInverses)}computeBoneTexture(){let e=Math.sqrt(this.bones.length*4);e=Math.ceil(e/4)*4,e=Math.max(e,4);let t=new Float32Array(e*e*4);t.set(this.boneMatrices);let n=new Kr(t,e,e,ti,mn);return n.needsUpdate=!0,this.boneMatrices=t,this.boneTexture=n,this}getBoneByName(e){for(let t=0,n=this.bones.length;t<n;t++){let s=this.bones[t];if(s.name===e)return s}}dispose(){this.boneTexture!==null&&(this.boneTexture.dispose(),this.boneTexture=null),this.previousBoneTexture!==null&&(this.previousBoneTexture.dispose(),this.previousBoneTexture=null)}fromJSON(e,t){this.uuid=e.uuid;for(let n=0,s=e.bones.length;n<s;n++){let r=e.bones[n],o=t[r];o===void 0&&(Ne("Skeleton: No bone found with UUID:",r),o=new Yr),this.bones.push(o),this.boneInverses.push(new Ge().fromArray(e.boneInverses[n]))}return this.init(),this}toJSON(){let e={metadata:{version:4.7,type:"Skeleton",generator:"Skeleton.toJSON"},bones:[],boneInverses:[]};e.uuid=this.uuid;let t=this.bones,n=this.boneInverses;for(let s=0,r=t.length;s<r;s++){let o=t[s];e.bones.push(o.uuid);let l=n[s];e.boneInverses.push(l.toArray())}return e}},es=class extends kt{constructor(e,t,n,s=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=s}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},Lr=new Ge,cm=new Ge,Fl=[],hm=new Cn,zx=new Ge,Wo=new tt,Xo=new Sn,Li=class extends tt{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new es(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let s=0;s<n;s++)this.setMatrixAt(s,zx)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new Cn),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Lr),hm.copy(e.boundingBox).applyMatrix4(Lr),this.boundingBox.union(hm)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new Sn),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Lr),Xo.copy(e.boundingSphere).applyMatrix4(Lr),this.boundingSphere.union(Xo)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let n=t.morphTargetInfluences,s=this.morphTexture.source.data.data,r=n.length+1,o=e*r+1;for(let l=0;l<n.length;l++)n[l]=s[o+l]}raycast(e,t){let n=this.matrixWorld,s=this.count;if(Wo.geometry=this.geometry,Wo.material=this.material,Wo.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Xo.copy(this.boundingSphere),Xo.applyMatrix4(n),e.ray.intersectsSphere(Xo)!==!1))for(let r=0;r<s;r++){this.getMatrixAt(r,Lr),cm.multiplyMatrices(n,Lr),Wo.matrixWorld=cm,Wo.raycast(e,Fl);for(let o=0,l=Fl.length;o<l;o++){let a=Fl[o];a.instanceId=r,a.object=this,t.push(a)}Fl.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new es(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let n=t.morphTargetInfluences,s=n.length+1;this.morphTexture===null&&(this.morphTexture=new Kr(new Float32Array(s*this.count),s,this.count,ho,mn));let r=this.morphTexture.source.data.data,o=0;for(let c=0;c<n.length;c++)o+=n[c];let l=this.geometry.morphTargetsRelative?1:1-o,a=s*e;return r[a]=l,r.set(n,a+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},Gs=new Sn,Hx=new ne(.5,.5),kl=new N,Ss=class{constructor(e=new Xn,t=new Xn,n=new Xn,s=new Xn,r=new Xn,o=new Xn){this.planes=[e,t,n,s,r,o]}set(e,t,n,s,r,o){let l=this.planes;return l[0].copy(e),l[1].copy(t),l[2].copy(n),l[3].copy(s),l[4].copy(r),l[5].copy(o),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=Qn,n=!1){let s=this.planes,r=e.elements,o=r[0],l=r[1],a=r[2],c=r[3],h=r[4],u=r[5],d=r[6],f=r[7],p=r[8],_=r[9],m=r[10],g=r[11],y=r[12],T=r[13],M=r[14],S=r[15];if(s[0].setComponents(c-o,f-h,g-p,S-y).normalize(),s[1].setComponents(c+o,f+h,g+p,S+y).normalize(),s[2].setComponents(c+l,f+u,g+_,S+T).normalize(),s[3].setComponents(c-l,f-u,g-_,S-T).normalize(),n)s[4].setComponents(a,d,m,M).normalize(),s[5].setComponents(c-a,f-d,g-m,S-M).normalize();else if(s[4].setComponents(c-a,f-d,g-m,S-M).normalize(),t===Qn)s[5].setComponents(c+a,f+d,g+m,S+M).normalize();else if(t===Br)s[5].setComponents(a,d,m,M).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Gs.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Gs.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Gs)}intersectsSprite(e){Gs.center.set(0,0,0);let t=Hx.distanceTo(e.center);return Gs.radius=.7071067811865476+t,Gs.applyMatrix4(e.matrixWorld),this.intersectsSphere(Gs)}intersectsSphere(e){let t=this.planes,n=e.center,s=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let s=t[n];if(kl.x=s.normal.x>0?e.max.x:e.min.x,kl.y=s.normal.y>0?e.max.y:e.min.y,kl.z=s.normal.z>0?e.max.z:e.min.z,s.distanceToPoint(kl)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},um=new Ge,oc=class i{constructor(){this.coordinateSystem=Qn,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let s=0;s<t.length;s++){let r=t[s];um.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[s]===void 0&&(n[s]=new Ss),n[s].setFromProjectionMatrix(um,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let s=0;s<e._count;s++)t[s]===void 0&&(t[s]=new Ss),t[s].copy(n[s]);return this._count=e._count,this}clone(){return new i().copy(this)}};var $r=class extends Un{constructor(e){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new Oe(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.linewidth=e.linewidth,this.linecap=e.linecap,this.linejoin=e.linejoin,this.fog=e.fog,this}},ac=new N,lc=new N,dm=new Ge,qo=new bs,Bl=new Sn,Au=new N,fm=new N,Zs=class extends $t{constructor(e=new Lt,t=new $r){super(),this.isLine=!0,this.type="Line",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[0];for(let s=1,r=t.count;s<r;s++)ac.fromBufferAttribute(t,s-1),lc.fromBufferAttribute(t,s),n[s]=n[s-1],n[s]+=ac.distanceTo(lc);e.setAttribute("lineDistance",new Ze(n,1))}else Ne("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.matrixWorld,r=e.params.Line.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Bl.copy(n.boundingSphere),Bl.applyMatrix4(s),Bl.radius+=r,e.ray.intersectsSphere(Bl)===!1)return;dm.copy(s).invert(),qo.copy(e.ray).applyMatrix4(dm);let l=r/s.getMaxScaleOnAxis(),a=l*l,c=this.isLineSegments?2:1,h=n.index,d=n.attributes.position;if(h!==null){let f=Math.max(0,o.start),p=Math.min(h.count,o.start+o.count);for(let _=f,m=p-1;_<m;_+=c){let g=h.getX(_),y=h.getX(_+1),T=zl(this,e,qo,a,g,y,_);T&&t.push(T)}if(this.isLineLoop){let _=h.getX(p-1),m=h.getX(f),g=zl(this,e,qo,a,_,m,p-1);g&&t.push(g)}}else{let f=Math.max(0,o.start),p=Math.min(d.count,o.start+o.count);for(let _=f,m=p-1;_<m;_+=c){let g=zl(this,e,qo,a,_,_+1,_);g&&t.push(g)}if(this.isLineLoop){let _=zl(this,e,qo,a,p-1,f,p-1);_&&t.push(_)}}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=s.length;r<o;r++){let l=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[l]=r}}}}};function zl(i,e,t,n,s,r,o){let l=i.geometry.attributes.position;if(ac.fromBufferAttribute(l,s),lc.fromBufferAttribute(l,r),t.distanceSqToSegment(ac,lc,Au,fm)>n)return;Au.applyMatrix4(i.matrixWorld);let c=e.ray.origin.distanceTo(Au);if(!(c<e.near||c>e.far))return{distance:c,point:fm.clone().applyMatrix4(i.matrixWorld),index:o,face:null,faceIndex:null,barycoord:null,object:i}}var pm=new N,mm=new N,ra=class extends Zs{constructor(e,t){super(e,t),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[];for(let s=0,r=t.count;s<r;s+=2)pm.fromBufferAttribute(t,s),mm.fromBufferAttribute(t,s+1),n[s]=s===0?0:n[s-1],n[s+1]=n[s]+pm.distanceTo(mm);e.setAttribute("lineDistance",new Ze(n,1))}else Ne("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}},oa=class extends Zs{constructor(e,t){super(e,t),this.isLineLoop=!0,this.type="LineLoop"}},Zr=class extends Un{constructor(e){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Oe(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.size=e.size,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},gm=new Ge,ku=new bs,Hl=new Sn,Gl=new N,Js=class extends $t{constructor(e=new Lt,t=new Zr){super(),this.isPoints=!0,this.type="Points",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,s=this.matrixWorld,r=e.params.Points.threshold,o=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),Hl.copy(n.boundingSphere),Hl.applyMatrix4(s),Hl.radius+=r,e.ray.intersectsSphere(Hl)===!1)return;gm.copy(s).invert(),ku.copy(e.ray).applyMatrix4(gm);let l=r/s.getMaxScaleOnAxis(),a=l*l,c=n.index,u=n.attributes.position;if(c!==null){let d=Math.max(0,o.start),f=Math.min(c.count,o.start+o.count);for(let p=d,_=f;p<_;p++){let m=c.getX(p);Gl.fromBufferAttribute(u,m),xm(Gl,m,a,s,e,t,this)}}else{let d=Math.max(0,o.start),f=Math.min(u.count,o.start+o.count);for(let p=d,_=f;p<_;p++)Gl.fromBufferAttribute(u,p),xm(Gl,p,a,s,e,t,this)}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let s=t[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,o=s.length;r<o;r++){let l=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[l]=r}}}}};function xm(i,e,t,n,s,r,o){let l=ku.distanceSqToPoint(i);if(l<t){let a=new N;ku.closestPointToPoint(i,a),a.applyMatrix4(n);let c=s.ray.origin.distanceTo(a);if(c<s.near||c>s.far)return;r.push({distance:c,distanceToRay:Math.sqrt(l),point:a,index:e,face:null,faceIndex:null,barycoord:null,object:o})}}var aa=class extends on{constructor(e=[],t=as,n,s,r,o,l,a,c,h){super(e,t,n,s,r,o,l,a,c,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},js=class extends on{constructor(e,t,n,s,r,o,l,a,c){super(e,t,n,s,r,o,l,a,c),this.isCanvasTexture=!0,this.needsUpdate=!0}};var mi=class extends on{constructor(e,t,n=gi,s,r,o,l=Pt,a=Pt,c,h=Ci,u=1){if(h!==Ci&&h!==zi)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let d={width:e,height:t,depth:u};super(d,s,r,o,l,a,h,n,c),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new Gr(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},la=class extends mi{constructor(e,t=gi,n=as,s,r,o=Pt,l=Pt,a,c=Ci){let h={width:e,height:e,depth:1},u=[h,h,h,h,h,h];super(e,e,t,n,s,r,o,l,a,c),this.image=u,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},ca=class extends on{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},Jr=class i extends Lt{constructor(e=1,t=1,n=1,s=1,r=1,o=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:s,heightSegments:r,depthSegments:o};let l=this;s=Math.floor(s),r=Math.floor(r),o=Math.floor(o);let a=[],c=[],h=[],u=[],d=0,f=0;p("z","y","x",-1,-1,n,t,e,o,r,0),p("z","y","x",1,-1,n,t,-e,o,r,1),p("x","z","y",1,1,e,n,t,s,o,2),p("x","z","y",1,-1,e,n,-t,s,o,3),p("x","y","z",1,-1,e,t,n,s,r,4),p("x","y","z",-1,-1,e,t,-n,s,r,5),this.setIndex(a),this.setAttribute("position",new Ze(c,3)),this.setAttribute("normal",new Ze(h,3)),this.setAttribute("uv",new Ze(u,2));function p(_,m,g,y,T,M,S,b,x,w,L){let C=M/x,U=S/w,I=M/2,D=S/2,k=b/2,B=x+1,K=w+1,G=0,Q=0,X=new N;for(let ee=0;ee<K;ee++){let de=ee*U-D;for(let Te=0;Te<B;Te++){let je=Te*C-I;X[_]=je*y,X[m]=de*T,X[g]=k,c.push(X.x,X.y,X.z),X[_]=0,X[m]=0,X[g]=b>0?1:-1,h.push(X.x,X.y,X.z),u.push(Te/x),u.push(1-ee/w),G+=1}}for(let ee=0;ee<w;ee++)for(let de=0;de<x;de++){let Te=d+de+B*ee,je=d+de+B*(ee+1),$=d+(de+1)+B*(ee+1),ve=d+(de+1)+B*ee;a.push(Te,je,ve),a.push(je,$,ve),Q+=6}l.addGroup(f,Q,L),f+=Q,d+=G}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var Ni=class i extends Lt{constructor(e=1,t=32,n=0,s=Math.PI*2){super(),this.type="CircleGeometry",this.parameters={radius:e,segments:t,thetaStart:n,thetaLength:s},t=Math.max(3,t);let r=[],o=[],l=[],a=[],c=new N,h=new ne;o.push(0,0,0),l.push(0,0,1),a.push(.5,.5);for(let u=0,d=3;u<=t;u++,d+=3){let f=n+u/t*s;c.x=e*Math.cos(f),c.y=e*Math.sin(f),o.push(c.x,c.y,c.z),l.push(0,0,1),h.x=(o[d]/e+1)/2,h.y=(o[d+1]/e+1)/2,a.push(h.x,h.y)}for(let u=1;u<=t;u++)r.push(u,u+1,0);this.setIndex(r),this.setAttribute("position",new Ze(o,3)),this.setAttribute("normal",new Ze(l,3)),this.setAttribute("uv",new Ze(a,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.segments,e.thetaStart,e.thetaLength)}},Qs=class i extends Lt{constructor(e=1,t=1,n=1,s=32,r=1,o=!1,l=0,a=Math.PI*2){super(),this.type="CylinderGeometry",this.parameters={radiusTop:e,radiusBottom:t,height:n,radialSegments:s,heightSegments:r,openEnded:o,thetaStart:l,thetaLength:a};let c=this;s=Math.floor(s),r=Math.floor(r);let h=[],u=[],d=[],f=[],p=0,_=[],m=n/2,g=0;y(),o===!1&&(e>0&&T(!0),t>0&&T(!1)),this.setIndex(h),this.setAttribute("position",new Ze(u,3)),this.setAttribute("normal",new Ze(d,3)),this.setAttribute("uv",new Ze(f,2));function y(){let M=new N,S=new N,b=0,x=(t-e)/n;for(let w=0;w<=r;w++){let L=[],C=w/r,U=C*(t-e)+e;for(let I=0;I<=s;I++){let D=I/s,k=D*a+l,B=Math.sin(k),K=Math.cos(k);S.x=U*B,S.y=-C*n+m,S.z=U*K,u.push(S.x,S.y,S.z),M.set(B,x,K).normalize(),d.push(M.x,M.y,M.z),f.push(D,1-C),L.push(p++)}_.push(L)}for(let w=0;w<s;w++)for(let L=0;L<r;L++){let C=_[L][w],U=_[L+1][w],I=_[L+1][w+1],D=_[L][w+1];(e>0||L!==0)&&(h.push(C,U,D),b+=3),(t>0||L!==r-1)&&(h.push(U,I,D),b+=3)}c.addGroup(g,b,0),g+=b}function T(M){let S=p,b=new ne,x=new N,w=0,L=M===!0?e:t,C=M===!0?1:-1;for(let I=1;I<=s;I++)u.push(0,m*C,0),d.push(0,C,0),f.push(.5,.5),p++;let U=p;for(let I=0;I<=s;I++){let k=I/s*a+l,B=Math.cos(k),K=Math.sin(k);x.x=L*K,x.y=m*C,x.z=L*B,u.push(x.x,x.y,x.z),d.push(0,C,0),b.x=B*.5+.5,b.y=K*.5*C+.5,f.push(b.x,b.y),p++}for(let I=0;I<s;I++){let D=S+I,k=U+I;M===!0?h.push(k,k+1,D):h.push(k+1,k,D),w+=3}c.addGroup(g,w,M===!0?1:2),g+=w}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radiusTop,e.radiusBottom,e.height,e.radialSegments,e.heightSegments,e.openEnded,e.thetaStart,e.thetaLength)}};var cc=class i extends Lt{constructor(e=[],t=[],n=1,s=0){super(),this.type="PolyhedronGeometry",this.parameters={vertices:e,indices:t,radius:n,detail:s};let r=[],o=[];l(s),c(n),h(),this.setAttribute("position",new Ze(r,3)),this.setAttribute("normal",new Ze(r.slice(),3)),this.setAttribute("uv",new Ze(o,2)),s===0?this.computeVertexNormals():this.normalizeNormals();function l(y){let T=new N,M=new N,S=new N;for(let b=0;b<t.length;b+=3)f(t[b+0],T),f(t[b+1],M),f(t[b+2],S),a(T,M,S,y)}function a(y,T,M,S){let b=S+1,x=[];for(let w=0;w<=b;w++){x[w]=[];let L=y.clone().lerp(M,w/b),C=T.clone().lerp(M,w/b),U=b-w;for(let I=0;I<=U;I++)I===0&&w===b?x[w][I]=L:x[w][I]=L.clone().lerp(C,I/U)}for(let w=0;w<b;w++)for(let L=0;L<2*(b-w)-1;L++){let C=Math.floor(L/2);L%2===0?(d(x[w][C+1]),d(x[w+1][C]),d(x[w][C])):(d(x[w][C+1]),d(x[w+1][C+1]),d(x[w+1][C]))}}function c(y){let T=new N;for(let M=0;M<r.length;M+=3)T.x=r[M+0],T.y=r[M+1],T.z=r[M+2],T.normalize().multiplyScalar(y),r[M+0]=T.x,r[M+1]=T.y,r[M+2]=T.z}function h(){let y=new N;for(let T=0;T<r.length;T+=3){y.x=r[T+0],y.y=r[T+1],y.z=r[T+2];let M=m(y)/2/Math.PI+.5,S=g(y)/Math.PI+.5;o.push(M,1-S)}p(),u()}function u(){for(let y=0;y<o.length;y+=6){let T=o[y+0],M=o[y+2],S=o[y+4],b=Math.max(T,M,S),x=Math.min(T,M,S);b>.9&&x<.1&&(T<.2&&(o[y+0]+=1),M<.2&&(o[y+2]+=1),S<.2&&(o[y+4]+=1))}}function d(y){r.push(y.x,y.y,y.z)}function f(y,T){let M=y*3;T.x=e[M+0],T.y=e[M+1],T.z=e[M+2]}function p(){let y=new N,T=new N,M=new N,S=new N,b=new ne,x=new ne,w=new ne;for(let L=0,C=0;L<r.length;L+=9,C+=6){y.set(r[L+0],r[L+1],r[L+2]),T.set(r[L+3],r[L+4],r[L+5]),M.set(r[L+6],r[L+7],r[L+8]),b.set(o[C+0],o[C+1]),x.set(o[C+2],o[C+3]),w.set(o[C+4],o[C+5]),S.copy(y).add(T).add(M).divideScalar(3);let U=m(S);_(b,C+0,y,U),_(x,C+2,T,U),_(w,C+4,M,U)}}function _(y,T,M,S){S<0&&y.x===1&&(o[T]=y.x-1),M.x===0&&M.z===0&&(o[T]=S/2/Math.PI+.5)}function m(y){return Math.atan2(y.z,-y.x)}function g(y){return Math.atan2(-y.y,Math.sqrt(y.x*y.x+y.z*y.z))}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.vertices,e.indices,e.radius,e.detail)}};var qn=class{constructor(){this.type="Curve",this.arcLengthDivisions=200,this.needsUpdate=!1,this.cacheArcLengths=null}getPoint(){Ne("Curve: .getPoint() not implemented.")}getPointAt(e,t){let n=this.getUtoTmapping(e);return this.getPoint(n,t)}getPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return t}getSpacedPoints(e=5){let t=[];for(let n=0;n<=e;n++)t.push(this.getPointAt(n/e));return t}getLength(){let e=this.getLengths();return e[e.length-1]}getLengths(e=this.arcLengthDivisions){if(this.cacheArcLengths&&this.cacheArcLengths.length===e+1&&!this.needsUpdate)return this.cacheArcLengths;this.needsUpdate=!1;let t=[],n,s=this.getPoint(0),r=0;t.push(0);for(let o=1;o<=e;o++)n=this.getPoint(o/e),r+=n.distanceTo(s),t.push(r),s=n;return this.cacheArcLengths=t,t}updateArcLengths(){this.needsUpdate=!0,this.getLengths()}getUtoTmapping(e,t=null){let n=this.getLengths(),s=0,r=n.length,o;t?o=t:o=e*n[r-1];let l=0,a=r-1,c;for(;l<=a;)if(s=Math.floor(l+(a-l)/2),c=n[s]-o,c<0)l=s+1;else if(c>0)a=s-1;else{a=s;break}if(s=a,n[s]===o)return s/(r-1);let h=n[s],d=n[s+1]-h,f=(o-h)/d;return(s+f)/(r-1)}getTangent(e,t){let s=e-1e-4,r=e+1e-4;s<0&&(s=0),r>1&&(r=1);let o=this.getPoint(s),l=this.getPoint(r),a=t||(o.isVector2?new ne:new N);return a.copy(l).sub(o).normalize(),a}getTangentAt(e,t){let n=this.getUtoTmapping(e);return this.getTangent(n,t)}computeFrenetFrames(e,t=!1){let n=new N,s=[],r=[],o=[],l=new N,a=new Ge;for(let f=0;f<=e;f++){let p=f/e;s[f]=this.getTangentAt(p,new N)}r[0]=new N,o[0]=new N;let c=Number.MAX_VALUE,h=Math.abs(s[0].x),u=Math.abs(s[0].y),d=Math.abs(s[0].z);h<=c&&(c=h,n.set(1,0,0)),u<=c&&(c=u,n.set(0,1,0)),d<=c&&n.set(0,0,1),l.crossVectors(s[0],n).normalize(),r[0].crossVectors(s[0],l),o[0].crossVectors(s[0],r[0]);for(let f=1;f<=e;f++){if(r[f]=r[f-1].clone(),o[f]=o[f-1].clone(),l.crossVectors(s[f-1],s[f]),l.length()>Number.EPSILON){l.normalize();let p=Math.acos(it(s[f-1].dot(s[f]),-1,1));r[f].applyMatrix4(a.makeRotationAxis(l,p))}o[f].crossVectors(s[f],r[f])}if(t===!0){let f=Math.acos(it(r[0].dot(r[e]),-1,1));f/=e,s[0].dot(l.crossVectors(r[0],r[e]))>0&&(f=-f);for(let p=1;p<=e;p++)r[p].applyMatrix4(a.makeRotationAxis(s[p],f*p)),o[p].crossVectors(s[p],r[p])}return{tangents:s,normals:r,binormals:o}}clone(){return new this.constructor().copy(this)}copy(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}toJSON(){let e={metadata:{version:4.7,type:"Curve",generator:"Curve.toJSON"}};return e.arcLengthDivisions=this.arcLengthDivisions,e.type=this.type,e}fromJSON(e){return this.arcLengthDivisions=e.arcLengthDivisions,this.cacheArcLengths=null,this}},jr=class extends qn{constructor(e=0,t=0,n=1,s=1,r=0,o=Math.PI*2,l=!1,a=0){super(),this.isEllipseCurve=!0,this.type="EllipseCurve",this.aX=e,this.aY=t,this.xRadius=n,this.yRadius=s,this.aStartAngle=r,this.aEndAngle=o,this.aClockwise=l,this.aRotation=a}getPoint(e,t=new ne){let n=t,s=Math.PI*2,r=this.aEndAngle-this.aStartAngle,o=Math.abs(r)<Number.EPSILON;for(;r<0;)r+=s;for(;r>s;)r-=s;r<Number.EPSILON&&(o?r=0:r=s),this.aClockwise===!0&&!o&&(r===s?r=-s:r=r-s);let l=this.aStartAngle+e*r,a=this.aX+this.xRadius*Math.cos(l),c=this.aY+this.yRadius*Math.sin(l);if(this.aRotation!==0){let h=Math.cos(this.aRotation),u=Math.sin(this.aRotation),d=a-this.aX,f=c-this.aY;a=d*h-f*u+this.aX,c=d*u+f*h+this.aY}return n.set(a,c)}copy(e){return super.copy(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}toJSON(){let e=super.toJSON();return e.aX=this.aX,e.aY=this.aY,e.xRadius=this.xRadius,e.yRadius=this.yRadius,e.aStartAngle=this.aStartAngle,e.aEndAngle=this.aEndAngle,e.aClockwise=this.aClockwise,e.aRotation=this.aRotation,e}fromJSON(e){return super.fromJSON(e),this.aX=e.aX,this.aY=e.aY,this.xRadius=e.xRadius,this.yRadius=e.yRadius,this.aStartAngle=e.aStartAngle,this.aEndAngle=e.aEndAngle,this.aClockwise=e.aClockwise,this.aRotation=e.aRotation,this}},hc=class extends jr{constructor(e,t,n,s,r,o){super(e,t,n,n,s,r,o),this.isArcCurve=!0,this.type="ArcCurve"}};function Sd(){let i=0,e=0,t=0,n=0;function s(r,o,l,a){i=r,e=l,t=-3*r+3*o-2*l-a,n=2*r-2*o+l+a}return{initCatmullRom:function(r,o,l,a,c){s(o,l,c*(l-r),c*(a-o))},initNonuniformCatmullRom:function(r,o,l,a,c,h,u){let d=(o-r)/c-(l-r)/(c+h)+(l-o)/h,f=(l-o)/h-(a-o)/(h+u)+(a-l)/u;d*=h,f*=h,s(o,l,d,f)},calc:function(r){let o=r*r,l=o*r;return i+e*r+t*o+n*l}}}var vm=new N,_m=new N,Ru=new Sd,Cu=new Sd,Iu=new Sd,uc=class extends qn{constructor(e=[],t=!1,n="centripetal",s=.5){super(),this.isCatmullRomCurve3=!0,this.type="CatmullRomCurve3",this.points=e,this.closed=t,this.curveType=n,this.tension=s}getPoint(e,t=new N){let n=t,s=this.points,r=s.length,o=(r-(this.closed?0:1))*e,l=Math.floor(o),a=o-l;this.closed?l+=l>0?0:(Math.floor(Math.abs(l)/r)+1)*r:a===0&&l===r-1&&(l=r-2,a=1);let c,h;this.closed||l>0?c=s[(l-1)%r]:(_m.subVectors(s[0],s[1]).add(s[0]),c=_m);let u=s[l%r],d=s[(l+1)%r];if(this.closed||l+2<r?h=s[(l+2)%r]:(vm.subVectors(s[r-1],s[r-2]).add(s[r-1]),h=vm),this.curveType==="centripetal"||this.curveType==="chordal"){let f=this.curveType==="chordal"?.5:.25,p=Math.pow(c.distanceToSquared(u),f),_=Math.pow(u.distanceToSquared(d),f),m=Math.pow(d.distanceToSquared(h),f);_<1e-4&&(_=1),p<1e-4&&(p=_),m<1e-4&&(m=_),Ru.initNonuniformCatmullRom(c.x,u.x,d.x,h.x,p,_,m),Cu.initNonuniformCatmullRom(c.y,u.y,d.y,h.y,p,_,m),Iu.initNonuniformCatmullRom(c.z,u.z,d.z,h.z,p,_,m)}else this.curveType==="catmullrom"&&(Ru.initCatmullRom(c.x,u.x,d.x,h.x,this.tension),Cu.initCatmullRom(c.y,u.y,d.y,h.y,this.tension),Iu.initCatmullRom(c.z,u.z,d.z,h.z,this.tension));return n.set(Ru.calc(a),Cu.calc(a),Iu.calc(a)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e.closed=this.closed,e.curveType=this.curveType,e.tension=this.tension,e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new N().fromArray(s))}return this.closed=e.closed,this.curveType=e.curveType,this.tension=e.tension,this}};function ym(i,e,t,n,s){let r=(n-e)*.5,o=(s-t)*.5,l=i*i,a=i*l;return(2*t-2*n+r+o)*a+(-3*t+3*n-2*r-o)*l+r*i+t}function Gx(i,e){let t=1-i;return t*t*e}function Vx(i,e){return 2*(1-i)*i*e}function Wx(i,e){return i*i*e}function Jo(i,e,t,n){return Gx(i,e)+Vx(i,t)+Wx(i,n)}function Xx(i,e){let t=1-i;return t*t*t*e}function qx(i,e){let t=1-i;return 3*t*t*i*e}function Yx(i,e){return 3*(1-i)*i*i*e}function Kx(i,e){return i*i*i*e}function jo(i,e,t,n,s){return Xx(i,e)+qx(i,t)+Yx(i,n)+Kx(i,s)}var ha=class extends qn{constructor(e=new ne,t=new ne,n=new ne,s=new ne){super(),this.isCubicBezierCurve=!0,this.type="CubicBezierCurve",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new ne){let n=t,s=this.v0,r=this.v1,o=this.v2,l=this.v3;return n.set(jo(e,s.x,r.x,o.x,l.x),jo(e,s.y,r.y,o.y,l.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},dc=class extends qn{constructor(e=new N,t=new N,n=new N,s=new N){super(),this.isCubicBezierCurve3=!0,this.type="CubicBezierCurve3",this.v0=e,this.v1=t,this.v2=n,this.v3=s}getPoint(e,t=new N){let n=t,s=this.v0,r=this.v1,o=this.v2,l=this.v3;return n.set(jo(e,s.x,r.x,o.x,l.x),jo(e,s.y,r.y,o.y,l.y),jo(e,s.z,r.z,o.z,l.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this.v3.copy(e.v3),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e.v3=this.v3.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this.v3.fromArray(e.v3),this}},ua=class extends qn{constructor(e=new ne,t=new ne){super(),this.isLineCurve=!0,this.type="LineCurve",this.v1=e,this.v2=t}getPoint(e,t=new ne){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new ne){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},fc=class extends qn{constructor(e=new N,t=new N){super(),this.isLineCurve3=!0,this.type="LineCurve3",this.v1=e,this.v2=t}getPoint(e,t=new N){let n=t;return e===1?n.copy(this.v2):(n.copy(this.v2).sub(this.v1),n.multiplyScalar(e).add(this.v1)),n}getPointAt(e,t){return this.getPoint(e,t)}getTangent(e,t=new N){return t.subVectors(this.v2,this.v1).normalize()}getTangentAt(e,t){return this.getTangent(e,t)}copy(e){return super.copy(e),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},da=class extends qn{constructor(e=new ne,t=new ne,n=new ne){super(),this.isQuadraticBezierCurve=!0,this.type="QuadraticBezierCurve",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new ne){let n=t,s=this.v0,r=this.v1,o=this.v2;return n.set(Jo(e,s.x,r.x,o.x),Jo(e,s.y,r.y,o.y)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},er=class extends qn{constructor(e=new N,t=new N,n=new N){super(),this.isQuadraticBezierCurve3=!0,this.type="QuadraticBezierCurve3",this.v0=e,this.v1=t,this.v2=n}getPoint(e,t=new N){let n=t,s=this.v0,r=this.v1,o=this.v2;return n.set(Jo(e,s.x,r.x,o.x),Jo(e,s.y,r.y,o.y),Jo(e,s.z,r.z,o.z)),n}copy(e){return super.copy(e),this.v0.copy(e.v0),this.v1.copy(e.v1),this.v2.copy(e.v2),this}toJSON(){let e=super.toJSON();return e.v0=this.v0.toArray(),e.v1=this.v1.toArray(),e.v2=this.v2.toArray(),e}fromJSON(e){return super.fromJSON(e),this.v0.fromArray(e.v0),this.v1.fromArray(e.v1),this.v2.fromArray(e.v2),this}},tr=class extends qn{constructor(e=[]){super(),this.isSplineCurve=!0,this.type="SplineCurve",this.points=e}getPoint(e,t=new ne){let n=t,s=this.points,r=(s.length-1)*e,o=Math.floor(r),l=r-o,a=s[o===0?o:o-1],c=s[o],h=s[o>s.length-2?s.length-1:o+1],u=s[o>s.length-3?s.length-1:o+2];return n.set(ym(l,a.x,c.x,h.x,u.x),ym(l,a.y,c.y,h.y,u.y)),n}copy(e){super.copy(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.points=[];for(let t=0,n=this.points.length;t<n;t++){let s=this.points[t];e.points.push(s.toArray())}return e}fromJSON(e){super.fromJSON(e),this.points=[];for(let t=0,n=e.points.length;t<n;t++){let s=e.points[t];this.points.push(new ne().fromArray(s))}return this}},pc=Object.freeze({__proto__:null,ArcCurve:hc,CatmullRomCurve3:uc,CubicBezierCurve:ha,CubicBezierCurve3:dc,EllipseCurve:jr,LineCurve:ua,LineCurve3:fc,QuadraticBezierCurve:da,QuadraticBezierCurve3:er,SplineCurve:tr}),mc=class extends qn{constructor(){super(),this.type="CurvePath",this.curves=[],this.autoClose=!1,this.cacheLengths=null}add(e){this.curves.push(e)}closePath(){let e=this.curves[0].getPoint(0),t=this.curves[this.curves.length-1].getPoint(1);if(!e.equals(t)){let n=e.isVector2===!0?"LineCurve":"LineCurve3";this.curves.push(new pc[n](t,e))}return this}getPoint(e,t){let n=e*this.getLength(),s=this.getCurveLengths(),r=0;for(;r<s.length;){if(s[r]>=n){let o=s[r]-n,l=this.curves[r],a=l.getLength(),c=a===0?0:1-o/a;return l.getPointAt(c,t)}r++}return null}getLength(){let e=this.getCurveLengths();return e[e.length-1]}updateArcLengths(){this.needsUpdate=!0,this.cacheLengths=null,this.getCurveLengths()}getCurveLengths(){if(this.cacheLengths&&this.cacheLengths.length===this.curves.length)return this.cacheLengths;let e=[],t=0;for(let n=0,s=this.curves.length;n<s;n++)t+=this.curves[n].getLength(),e.push(t);return this.cacheLengths=e,e}getSpacedPoints(e=40){let t=[];for(let n=0;n<=e;n++)t.push(this.getPoint(n/e));return this.autoClose&&t.push(t[0]),t}getPoints(e=12){let t=[],n;for(let s=0,r=this.curves;s<r.length;s++){let o=r[s],l=o.isEllipseCurve?e*2:o.isLineCurve||o.isLineCurve3?1:o.isSplineCurve?e*o.points.length:e,a=o.getPoints(l);for(let c=0;c<a.length;c++){let h=a[c];n&&n.equals(h)||(t.push(h),n=h)}}return this.autoClose&&t.length>1&&!t[t.length-1].equals(t[0])&&t.push(t[0]),t}copy(e){super.copy(e),this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(s.clone())}return this.autoClose=e.autoClose,this.cacheLengths=null,this}toJSON(){let e=super.toJSON();e.autoClose=this.autoClose,e.curves=[];for(let t=0,n=this.curves.length;t<n;t++){let s=this.curves[t];e.curves.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.autoClose=e.autoClose,this.curves=[];for(let t=0,n=e.curves.length;t<n;t++){let s=e.curves[t];this.curves.push(new pc[s.type]().fromJSON(s))}return this.cacheLengths=null,this}},fa=class extends mc{constructor(e){super(),this.type="Path",this.currentPoint=new ne,e&&this.setFromPoints(e)}setFromPoints(e){this.moveTo(e[0].x,e[0].y);for(let t=1,n=e.length;t<n;t++)this.lineTo(e[t].x,e[t].y);return this}moveTo(e,t){return this.currentPoint.set(e,t),this}lineTo(e,t){let n=new ua(this.currentPoint.clone(),new ne(e,t));return this.curves.push(n),this.currentPoint.set(e,t),this}quadraticCurveTo(e,t,n,s){let r=new da(this.currentPoint.clone(),new ne(e,t),new ne(n,s));return this.curves.push(r),this.currentPoint.set(n,s),this}bezierCurveTo(e,t,n,s,r,o){let l=new ha(this.currentPoint.clone(),new ne(e,t),new ne(n,s),new ne(r,o));return this.curves.push(l),this.currentPoint.set(r,o),this}splineThru(e){let t=[this.currentPoint.clone()].concat(e),n=new tr(t);return this.curves.push(n),this.currentPoint.copy(e[e.length-1]),this}arc(e,t,n,s,r,o){let l=this.currentPoint.x,a=this.currentPoint.y;return this.absarc(e+l,t+a,n,s,r,o),this}absarc(e,t,n,s,r,o){return this.absellipse(e,t,n,n,s,r,o),this}ellipse(e,t,n,s,r,o,l,a){let c=this.currentPoint.x,h=this.currentPoint.y;return this.absellipse(e+c,t+h,n,s,r,o,l,a),this}absellipse(e,t,n,s,r,o,l,a){let c=new jr(e,t,n,s,r,o,l,a);if(this.curves.length>0){let u=c.getPoint(0);u.equals(this.currentPoint)||this.lineTo(u.x,u.y)}this.curves.push(c);let h=c.getPoint(1);return this.currentPoint.copy(h),this}copy(e){return super.copy(e),this.currentPoint.copy(e.currentPoint),this}toJSON(){let e=super.toJSON();return e.currentPoint=this.currentPoint.toArray(),e}fromJSON(e){return super.fromJSON(e),this.currentPoint.fromArray(e.currentPoint),this}},Qr=class extends fa{constructor(e){super(e),this.uuid=xi(),this.type="Shape",this.holes=[]}getPointsHoles(e){let t=[];for(let n=0,s=this.holes.length;n<s;n++)t[n]=this.holes[n].getPoints(e);return t}extractPoints(e){return{shape:this.getPoints(e),holes:this.getPointsHoles(e)}}copy(e){super.copy(e),this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(s.clone())}return this}toJSON(){let e=super.toJSON();e.uuid=this.uuid,e.holes=[];for(let t=0,n=this.holes.length;t<n;t++){let s=this.holes[t];e.holes.push(s.toJSON())}return e}fromJSON(e){super.fromJSON(e),this.uuid=e.uuid,this.holes=[];for(let t=0,n=e.holes.length;t<n;t++){let s=e.holes[t];this.holes.push(new fa().fromJSON(s))}return this}};function $x(i,e,t=2){let n=e&&e.length,s=n?e[0]*t:i.length,r=gg(i,0,s,t,!0),o=[];if(!r||r.next===r.prev)return o;let l,a,c;if(n&&(r=ev(i,e,r,t)),i.length>80*t){l=i[0],a=i[1];let h=l,u=a;for(let d=t;d<s;d+=t){let f=i[d],p=i[d+1];f<l&&(l=f),p<a&&(a=p),f>h&&(h=f),p>u&&(u=p)}c=Math.max(h-l,u-a),c=c!==0?32767/c:0}return pa(r,o,t,l,a,c,0),o}function gg(i,e,t,n,s){let r;if(s===uv(i,e,t,n)>0)for(let o=e;o<t;o+=n)r=Mm(o/n|0,i[o],i[o+1],r);else for(let o=t-n;o>=e;o-=n)r=Mm(o/n|0,i[o],i[o+1],r);return r&&eo(r,r.next)&&(ga(r),r=r.next),r}function nr(i,e){if(!i)return i;e||(e=i);let t=i,n;do if(n=!1,!t.steiner&&(eo(t,t.next)||Gt(t.prev,t,t.next)===0)){if(ga(t),t=e=t.prev,t===t.next)break;n=!0}else t=t.next;while(n||t!==e);return e}function pa(i,e,t,n,s,r,o){if(!i)return;!o&&r&&rv(i,n,s,r);let l=i;for(;i.prev!==i.next;){let a=i.prev,c=i.next;if(r?Jx(i,n,s,r):Zx(i)){e.push(a.i,i.i,c.i),ga(i),i=c.next,l=c.next;continue}if(i=c,i===l){o?o===1?(i=jx(nr(i),e),pa(i,e,t,n,s,r,2)):o===2&&Qx(i,e,t,n,s,r):pa(nr(i),e,t,n,s,r,1);break}}}function Zx(i){let e=i.prev,t=i,n=i.next;if(Gt(e,t,n)>=0)return!1;let s=e.x,r=t.x,o=n.x,l=e.y,a=t.y,c=n.y,h=Math.min(s,r,o),u=Math.min(l,a,c),d=Math.max(s,r,o),f=Math.max(l,a,c),p=n.next;for(;p!==e;){if(p.x>=h&&p.x<=d&&p.y>=u&&p.y<=f&&Yo(s,l,r,a,o,c,p.x,p.y)&&Gt(p.prev,p,p.next)>=0)return!1;p=p.next}return!0}function Jx(i,e,t,n){let s=i.prev,r=i,o=i.next;if(Gt(s,r,o)>=0)return!1;let l=s.x,a=r.x,c=o.x,h=s.y,u=r.y,d=o.y,f=Math.min(l,a,c),p=Math.min(h,u,d),_=Math.max(l,a,c),m=Math.max(h,u,d),g=Bu(f,p,e,t,n),y=Bu(_,m,e,t,n),T=i.prevZ,M=i.nextZ;for(;T&&T.z>=g&&M&&M.z<=y;){if(T.x>=f&&T.x<=_&&T.y>=p&&T.y<=m&&T!==s&&T!==o&&Yo(l,h,a,u,c,d,T.x,T.y)&&Gt(T.prev,T,T.next)>=0||(T=T.prevZ,M.x>=f&&M.x<=_&&M.y>=p&&M.y<=m&&M!==s&&M!==o&&Yo(l,h,a,u,c,d,M.x,M.y)&&Gt(M.prev,M,M.next)>=0))return!1;M=M.nextZ}for(;T&&T.z>=g;){if(T.x>=f&&T.x<=_&&T.y>=p&&T.y<=m&&T!==s&&T!==o&&Yo(l,h,a,u,c,d,T.x,T.y)&&Gt(T.prev,T,T.next)>=0)return!1;T=T.prevZ}for(;M&&M.z<=y;){if(M.x>=f&&M.x<=_&&M.y>=p&&M.y<=m&&M!==s&&M!==o&&Yo(l,h,a,u,c,d,M.x,M.y)&&Gt(M.prev,M,M.next)>=0)return!1;M=M.nextZ}return!0}function jx(i,e){let t=i;do{let n=t.prev,s=t.next.next;!eo(n,s)&&vg(n,t,t.next,s)&&ma(n,s)&&ma(s,n)&&(e.push(n.i,t.i,s.i),ga(t),ga(t.next),t=i=s),t=t.next}while(t!==i);return nr(t)}function Qx(i,e,t,n,s,r){let o=i;do{let l=o.next.next;for(;l!==o.prev;){if(o.i!==l.i&&lv(o,l)){let a=_g(o,l);o=nr(o,o.next),a=nr(a,a.next),pa(o,e,t,n,s,r,0),pa(a,e,t,n,s,r,0);return}l=l.next}o=o.next}while(o!==i)}function ev(i,e,t,n){let s=[];for(let r=0,o=e.length;r<o;r++){let l=e[r]*n,a=r<o-1?e[r+1]*n:i.length,c=gg(i,l,a,n,!1);c===c.next&&(c.steiner=!0),s.push(av(c))}s.sort(tv);for(let r=0;r<s.length;r++)t=nv(s[r],t);return t}function tv(i,e){let t=i.x-e.x;if(t===0&&(t=i.y-e.y,t===0)){let n=(i.next.y-i.y)/(i.next.x-i.x),s=(e.next.y-e.y)/(e.next.x-e.x);t=n-s}return t}function nv(i,e){let t=iv(i,e);if(!t)return e;let n=_g(t,i);return nr(n,n.next),nr(t,t.next)}function iv(i,e){let t=e,n=i.x,s=i.y,r=-1/0,o;if(eo(i,t))return t;do{if(eo(i,t.next))return t.next;if(s<=t.y&&s>=t.next.y&&t.next.y!==t.y){let u=t.x+(s-t.y)*(t.next.x-t.x)/(t.next.y-t.y);if(u<=n&&u>r&&(r=u,o=t.x<t.next.x?t:t.next,u===n))return o}t=t.next}while(t!==e);if(!o)return null;let l=o,a=o.x,c=o.y,h=1/0;t=o;do{if(n>=t.x&&t.x>=a&&n!==t.x&&xg(s<c?n:r,s,a,c,s<c?r:n,s,t.x,t.y)){let u=Math.abs(s-t.y)/(n-t.x);ma(t,i)&&(u<h||u===h&&(t.x>o.x||t.x===o.x&&sv(o,t)))&&(o=t,h=u)}t=t.next}while(t!==l);return o}function sv(i,e){return Gt(i.prev,i,e.prev)<0&&Gt(e.next,i,i.next)<0}function rv(i,e,t,n){let s=i;do s.z===0&&(s.z=Bu(s.x,s.y,e,t,n)),s.prevZ=s.prev,s.nextZ=s.next,s=s.next;while(s!==i);s.prevZ.nextZ=null,s.prevZ=null,ov(s)}function ov(i){let e,t=1;do{let n=i,s;i=null;let r=null;for(e=0;n;){e++;let o=n,l=0;for(let c=0;c<t&&(l++,o=o.nextZ,!!o);c++);let a=t;for(;l>0||a>0&&o;)l!==0&&(a===0||!o||n.z<=o.z)?(s=n,n=n.nextZ,l--):(s=o,o=o.nextZ,a--),r?r.nextZ=s:i=s,s.prevZ=r,r=s;n=o}r.nextZ=null,t*=2}while(e>1);return i}function Bu(i,e,t,n,s){return i=(i-t)*s|0,e=(e-n)*s|0,i=(i|i<<8)&16711935,i=(i|i<<4)&252645135,i=(i|i<<2)&858993459,i=(i|i<<1)&1431655765,e=(e|e<<8)&16711935,e=(e|e<<4)&252645135,e=(e|e<<2)&858993459,e=(e|e<<1)&1431655765,i|e<<1}function av(i){let e=i,t=i;do(e.x<t.x||e.x===t.x&&e.y<t.y)&&(t=e),e=e.next;while(e!==i);return t}function xg(i,e,t,n,s,r,o,l){return(s-o)*(e-l)>=(i-o)*(r-l)&&(i-o)*(n-l)>=(t-o)*(e-l)&&(t-o)*(r-l)>=(s-o)*(n-l)}function Yo(i,e,t,n,s,r,o,l){return!(i===o&&e===l)&&xg(i,e,t,n,s,r,o,l)}function lv(i,e){return i.next.i!==e.i&&i.prev.i!==e.i&&!cv(i,e)&&(ma(i,e)&&ma(e,i)&&hv(i,e)&&(Gt(i.prev,i,e.prev)||Gt(i,e.prev,e))||eo(i,e)&&Gt(i.prev,i,i.next)>0&&Gt(e.prev,e,e.next)>0)}function Gt(i,e,t){return(e.y-i.y)*(t.x-e.x)-(e.x-i.x)*(t.y-e.y)}function eo(i,e){return i.x===e.x&&i.y===e.y}function vg(i,e,t,n){let s=Wl(Gt(i,e,t)),r=Wl(Gt(i,e,n)),o=Wl(Gt(t,n,i)),l=Wl(Gt(t,n,e));return!!(s!==r&&o!==l||s===0&&Vl(i,t,e)||r===0&&Vl(i,n,e)||o===0&&Vl(t,i,n)||l===0&&Vl(t,e,n))}function Vl(i,e,t){return e.x<=Math.max(i.x,t.x)&&e.x>=Math.min(i.x,t.x)&&e.y<=Math.max(i.y,t.y)&&e.y>=Math.min(i.y,t.y)}function Wl(i){return i>0?1:i<0?-1:0}function cv(i,e){let t=i;do{if(t.i!==i.i&&t.next.i!==i.i&&t.i!==e.i&&t.next.i!==e.i&&vg(t,t.next,i,e))return!0;t=t.next}while(t!==i);return!1}function ma(i,e){return Gt(i.prev,i,i.next)<0?Gt(i,e,i.next)>=0&&Gt(i,i.prev,e)>=0:Gt(i,e,i.prev)<0||Gt(i,i.next,e)<0}function hv(i,e){let t=i,n=!1,s=(i.x+e.x)/2,r=(i.y+e.y)/2;do t.y>r!=t.next.y>r&&t.next.y!==t.y&&s<(t.next.x-t.x)*(r-t.y)/(t.next.y-t.y)+t.x&&(n=!n),t=t.next;while(t!==i);return n}function _g(i,e){let t=zu(i.i,i.x,i.y),n=zu(e.i,e.x,e.y),s=i.next,r=e.prev;return i.next=e,e.prev=i,t.next=s,s.prev=t,n.next=t,t.prev=n,r.next=n,n.prev=r,n}function Mm(i,e,t,n){let s=zu(i,e,t);return n?(s.next=n.next,s.prev=n,n.next.prev=s,n.next=s):(s.prev=s,s.next=s),s}function ga(i){i.next.prev=i.prev,i.prev.next=i.next,i.prevZ&&(i.prevZ.nextZ=i.nextZ),i.nextZ&&(i.nextZ.prevZ=i.prevZ)}function zu(i,e,t){return{i,x:e,y:t,prev:null,next:null,z:0,prevZ:null,nextZ:null,steiner:!1}}function uv(i,e,t,n){let s=0;for(let r=e,o=t-n;r<t;r+=n)s+=(i[o]-i[r])*(i[r+1]+i[o+1]),o=r;return s}var Hu=class{static triangulate(e,t,n=2){return $x(e,t,n)}},Vs=class i{static area(e){let t=e.length,n=0;for(let s=t-1,r=0;r<t;s=r++)n+=e[s].x*e[r].y-e[r].x*e[s].y;return n*.5}static isClockWise(e){return i.area(e)<0}static triangulateShape(e,t){let n=[],s=[],r=[];bm(e),Sm(n,e);let o=e.length;t.forEach(bm);for(let a=0;a<t.length;a++)s.push(o),o+=t[a].length,Sm(n,t[a]);let l=Hu.triangulate(n,s);for(let a=0;a<l.length;a+=3)r.push(l.slice(a,a+3));return r}};function bm(i){let e=i.length;e>2&&i[e-1].equals(i[0])&&i.pop()}function Sm(i,e){for(let t=0;t<e.length;t++)i.push(e[t].x),i.push(e[t].y)}var xa=class i extends Lt{constructor(e=new Qr([new ne(.5,.5),new ne(-.5,.5),new ne(-.5,-.5),new ne(.5,-.5)]),t={}){super(),this.type="ExtrudeGeometry",this.parameters={shapes:e,options:t},e=Array.isArray(e)?e:[e];let n=this,s=[],r=[];for(let l=0,a=e.length;l<a;l++){let c=e[l];o(c)}this.setAttribute("position",new Ze(s,3)),this.setAttribute("uv",new Ze(r,2)),this.computeVertexNormals();function o(l){let a=[],c=t.curveSegments!==void 0?t.curveSegments:12,h=t.steps!==void 0?t.steps:1,u=t.depth!==void 0?t.depth:1,d=t.bevelEnabled!==void 0?t.bevelEnabled:!0,f=t.bevelThickness!==void 0?t.bevelThickness:.2,p=t.bevelSize!==void 0?t.bevelSize:f-.1,_=t.bevelOffset!==void 0?t.bevelOffset:0,m=t.bevelSegments!==void 0?t.bevelSegments:3,g=t.extrudePath,y=t.UVGenerator!==void 0?t.UVGenerator:dv,T,M=!1,S,b,x,w;if(g){T=g.getSpacedPoints(h),M=!0,d=!1;let te=g.isCatmullRomCurve3?g.closed:!1;S=g.computeFrenetFrames(h,te),b=new N,x=new N,w=new N}d||(m=0,f=0,p=0,_=0);let L=l.extractPoints(c),C=L.shape,U=L.holes;!Vs.isClockWise(C)&&(C=C.reverse());for(let te=0,he=U.length;te<he;te++){let ae=U[te];Vs.isClockWise(ae)&&(U[te]=ae.reverse())}function D(te){let ae=10000000000000001e-36,Ee=te[0];for(let ge=1;ge<=te.length;ge++){let et=ge%te.length,De=te[et],ut=De.x-Ee.x,gt=De.y-Ee.y,St=ut*ut+gt*gt,F=Math.max(Math.abs(De.x),Math.abs(De.y),Math.abs(Ee.x),Math.abs(Ee.y)),Jt=ae*F*F;if(St<=Jt){te.splice(et,1),ge--;continue}Ee=De}}D(C),U.forEach(D);let k=U.length,B=C;for(let te=0;te<k;te++){let he=U[te];C=C.concat(he)}function K(te,he,ae){return he||He("ExtrudeGeometry: vec does not exist"),te.clone().addScaledVector(he,ae)}let G=C.length;function Q(te,he,ae){let Ee,ge,et,De=te.x-he.x,ut=te.y-he.y,gt=ae.x-te.x,St=ae.y-te.y,F=De*De+ut*ut,Jt=De*St-ut*gt;if(Math.abs(Jt)>Number.EPSILON){let dt=Math.sqrt(F),Nt=Math.sqrt(gt*gt+St*St),le=he.x-ut/dt,Xt=he.y+De/dt,ze=ae.x-St/Nt,$e=ae.y+gt/Nt,R=((ze-le)*St-($e-Xt)*gt)/(De*St-ut*gt);Ee=le+De*R-te.x,ge=Xt+ut*R-te.y;let E=Ee*Ee+ge*ge;if(E<=2)return new ne(Ee,ge);et=Math.sqrt(E/2)}else{let dt=!1;De>Number.EPSILON?gt>Number.EPSILON&&(dt=!0):De<-Number.EPSILON?gt<-Number.EPSILON&&(dt=!0):Math.sign(ut)===Math.sign(St)&&(dt=!0),dt?(Ee=-ut,ge=De,et=Math.sqrt(F)):(Ee=De,ge=ut,et=Math.sqrt(F/2))}return new ne(Ee/et,ge/et)}let X=[];for(let te=0,he=B.length,ae=he-1,Ee=te+1;te<he;te++,ae++,Ee++)ae===he&&(ae=0),Ee===he&&(Ee=0),X[te]=Q(B[te],B[ae],B[Ee]);let ee=[],de,Te=X.concat();for(let te=0,he=k;te<he;te++){let ae=U[te];de=[];for(let Ee=0,ge=ae.length,et=ge-1,De=Ee+1;Ee<ge;Ee++,et++,De++)et===ge&&(et=0),De===ge&&(De=0),de[Ee]=Q(ae[Ee],ae[et],ae[De]);ee.push(de),Te=Te.concat(de)}let je;if(m===0)je=Vs.triangulateShape(B,U);else{let te=[],he=[];for(let ae=0;ae<m;ae++){let Ee=ae/m,ge=f*Math.cos(Ee*Math.PI/2),et=p*Math.sin(Ee*Math.PI/2)+_;for(let De=0,ut=B.length;De<ut;De++){let gt=K(B[De],X[De],et);ke(gt.x,gt.y,-ge),Ee===0&&te.push(gt)}for(let De=0,ut=k;De<ut;De++){let gt=U[De];de=ee[De];let St=[];for(let F=0,Jt=gt.length;F<Jt;F++){let dt=K(gt[F],de[F],et);ke(dt.x,dt.y,-ge),Ee===0&&St.push(dt)}Ee===0&&he.push(St)}}je=Vs.triangulateShape(te,he)}let $=je.length,ve=p+_;for(let te=0;te<G;te++){let he=d?K(C[te],Te[te],ve):C[te];M?(x.copy(S.normals[0]).multiplyScalar(he.x),b.copy(S.binormals[0]).multiplyScalar(he.y),w.copy(T[0]).add(x).add(b),ke(w.x,w.y,w.z)):ke(he.x,he.y,0)}for(let te=1;te<=h;te++)for(let he=0;he<G;he++){let ae=d?K(C[he],Te[he],ve):C[he];M?(x.copy(S.normals[te]).multiplyScalar(ae.x),b.copy(S.binormals[te]).multiplyScalar(ae.y),w.copy(T[te]).add(x).add(b),ke(w.x,w.y,w.z)):ke(ae.x,ae.y,u/h*te)}for(let te=m-1;te>=0;te--){let he=te/m,ae=f*Math.cos(he*Math.PI/2),Ee=p*Math.sin(he*Math.PI/2)+_;for(let ge=0,et=B.length;ge<et;ge++){let De=K(B[ge],X[ge],Ee);ke(De.x,De.y,u+ae)}for(let ge=0,et=U.length;ge<et;ge++){let De=U[ge];de=ee[ge];for(let ut=0,gt=De.length;ut<gt;ut++){let St=K(De[ut],de[ut],Ee);M?ke(St.x,St.y+T[h-1].y,T[h-1].x+ae):ke(St.x,St.y,u+ae)}}}Ae(),Fe();function Ae(){let te=s.length/3;if(d){let he=0,ae=G*he;for(let Ee=0;Ee<$;Ee++){let ge=je[Ee];Bt(ge[2]+ae,ge[1]+ae,ge[0]+ae)}he=h+m*2,ae=G*he;for(let Ee=0;Ee<$;Ee++){let ge=je[Ee];Bt(ge[0]+ae,ge[1]+ae,ge[2]+ae)}}else{for(let he=0;he<$;he++){let ae=je[he];Bt(ae[2],ae[1],ae[0])}for(let he=0;he<$;he++){let ae=je[he];Bt(ae[0]+G*h,ae[1]+G*h,ae[2]+G*h)}}n.addGroup(te,s.length/3-te,0)}function Fe(){let te=s.length/3,he=0;_e(B,he),he+=B.length;for(let ae=0,Ee=U.length;ae<Ee;ae++){let ge=U[ae];_e(ge,he),he+=ge.length}n.addGroup(te,s.length/3-te,1)}function _e(te,he){let ae=te.length;for(;--ae>=0;){let Ee=ae,ge=ae-1;ge<0&&(ge=te.length-1);for(let et=0,De=h+m*2;et<De;et++){let ut=G*et,gt=G*(et+1),St=he+Ee+ut,F=he+ge+ut,Jt=he+ge+gt,dt=he+Ee+gt;Be(St,F,Jt,dt)}}}function ke(te,he,ae){a.push(te),a.push(he),a.push(ae)}function Bt(te,he,ae){lt(te),lt(he),lt(ae);let Ee=s.length/3,ge=y.generateTopUV(n,s,Ee-3,Ee-2,Ee-1);vt(ge[0]),vt(ge[1]),vt(ge[2])}function Be(te,he,ae,Ee){lt(te),lt(he),lt(Ee),lt(he),lt(ae),lt(Ee);let ge=s.length/3,et=y.generateSideWallUV(n,s,ge-6,ge-3,ge-2,ge-1);vt(et[0]),vt(et[1]),vt(et[3]),vt(et[1]),vt(et[2]),vt(et[3])}function lt(te){s.push(a[te*3+0]),s.push(a[te*3+1]),s.push(a[te*3+2])}function vt(te){r.push(te.x),r.push(te.y)}}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}toJSON(){let e=super.toJSON(),t=this.parameters.shapes,n=this.parameters.options;return fv(t,n,e)}static fromJSON(e,t){let n=[];for(let r=0,o=e.shapes.length;r<o;r++){let l=t[e.shapes[r]];n.push(l)}let s=e.options.extrudePath;return s!==void 0&&(e.options.extrudePath=new pc[s.type]().fromJSON(s)),new i(n,e.options)}},dv={generateTopUV:function(i,e,t,n,s){let r=e[t*3],o=e[t*3+1],l=e[n*3],a=e[n*3+1],c=e[s*3],h=e[s*3+1];return[new ne(r,o),new ne(l,a),new ne(c,h)]},generateSideWallUV:function(i,e,t,n,s,r){let o=e[t*3],l=e[t*3+1],a=e[t*3+2],c=e[n*3],h=e[n*3+1],u=e[n*3+2],d=e[s*3],f=e[s*3+1],p=e[s*3+2],_=e[r*3],m=e[r*3+1],g=e[r*3+2];return Math.abs(l-h)<Math.abs(o-c)?[new ne(o,1-a),new ne(c,1-u),new ne(d,1-p),new ne(_,1-g)]:[new ne(l,1-a),new ne(h,1-u),new ne(f,1-p),new ne(m,1-g)]}};function fv(i,e,t){if(t.shapes=[],Array.isArray(i))for(let n=0,s=i.length;n<s;n++){let r=i[n];t.shapes.push(r.uuid)}else t.shapes.push(i.uuid);return t.options=Object.assign({},e),e.extrudePath!==void 0&&(t.options.extrudePath=e.extrudePath.toJSON()),t}var va=class i extends cc{constructor(e=1,t=0){let n=(1+Math.sqrt(5))/2,s=[-1,n,0,1,n,0,-1,-n,0,1,-n,0,0,-1,n,0,1,n,0,-1,-n,0,1,-n,n,0,-1,n,0,1,-n,0,-1,-n,0,1],r=[0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1];super(s,r,e,t),this.type="IcosahedronGeometry",this.parameters={radius:e,detail:t}}static fromJSON(e){return new i(e.radius,e.detail)}},_a=class i extends Lt{constructor(e=[new ne(0,-.5),new ne(.5,0),new ne(0,.5)],t=12,n=0,s=Math.PI*2){super(),this.type="LatheGeometry",this.parameters={points:e,segments:t,phiStart:n,phiLength:s},t=Math.floor(t),s=it(s,0,Math.PI*2);let r=[],o=[],l=[],a=[],c=[],h=1/t,u=new N,d=new ne,f=new N,p=new N,_=new N,m=0,g=0;for(let y=0;y<=e.length-1;y++)switch(y){case 0:m=e[y+1].x-e[y].x,g=e[y+1].y-e[y].y,f.x=g*1,f.y=-m,f.z=g*0,_.copy(f),f.normalize(),a.push(f.x,f.y,f.z);break;case e.length-1:_.normalize(),a.push(_.x,_.y,_.z);break;default:m=e[y+1].x-e[y].x,g=e[y+1].y-e[y].y,f.x=g*1,f.y=-m,f.z=g*0,p.copy(f),f.x+=_.x,f.y+=_.y,f.z+=_.z,f.normalize(),a.push(f.x,f.y,f.z),_.copy(p)}for(let y=0;y<=t;y++){let T=n+y*h*s,M=Math.sin(T),S=Math.cos(T);for(let b=0;b<=e.length-1;b++){u.x=e[b].x*M,u.y=e[b].y,u.z=e[b].x*S,o.push(u.x,u.y,u.z),d.x=y/t,d.y=b/(e.length-1),l.push(d.x,d.y);let x=a[3*b+0]*M,w=a[3*b+1],L=a[3*b+0]*S;c.push(x,w,L)}}for(let y=0;y<t;y++)for(let T=0;T<e.length-1;T++){let M=T+y*e.length,S=M,b=M+e.length,x=M+e.length+1,w=M+1;r.push(S,b,w),r.push(x,w,b)}this.setIndex(r),this.setAttribute("position",new Ze(o,3)),this.setAttribute("uv",new Ze(l,2)),this.setAttribute("normal",new Ze(c,3))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.points,e.segments,e.phiStart,e.phiLength)}};var On=class i extends Lt{constructor(e=1,t=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:s};let r=e/2,o=t/2,l=Math.floor(n),a=Math.floor(s),c=l+1,h=a+1,u=e/l,d=t/a,f=[],p=[],_=[],m=[];for(let g=0;g<h;g++){let y=g*d-o;for(let T=0;T<c;T++){let M=T*u-r;p.push(M,-y,0),_.push(0,0,1),m.push(T/l),m.push(1-g/a)}}for(let g=0;g<a;g++)for(let y=0;y<l;y++){let T=y+c*g,M=y+c*(g+1),S=y+1+c*(g+1),b=y+1+c*g;f.push(T,M,b),f.push(M,S,b)}this.setIndex(f),this.setAttribute("position",new Ze(p,3)),this.setAttribute("normal",new Ze(_,3)),this.setAttribute("uv",new Ze(m,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}},ya=class i extends Lt{constructor(e=.5,t=1,n=32,s=1,r=0,o=Math.PI*2){super(),this.type="RingGeometry",this.parameters={innerRadius:e,outerRadius:t,thetaSegments:n,phiSegments:s,thetaStart:r,thetaLength:o},n=Math.max(3,n),s=Math.max(1,s);let l=[],a=[],c=[],h=[],u=e,d=(t-e)/s,f=new N,p=new ne;for(let _=0;_<=s;_++){for(let m=0;m<=n;m++){let g=r+m/n*o;f.x=u*Math.cos(g),f.y=u*Math.sin(g),a.push(f.x,f.y,f.z),c.push(0,0,1),p.x=(f.x/t+1)/2,p.y=(f.y/t+1)/2,h.push(p.x,p.y)}u+=d}for(let _=0;_<s;_++){let m=_*(n+1);for(let g=0;g<n;g++){let y=g+m,T=y,M=y+n+1,S=y+n+2,b=y+1;l.push(T,M,b),l.push(M,S,b)}}this.setIndex(l),this.setAttribute("position",new Ze(a,3)),this.setAttribute("normal",new Ze(c,3)),this.setAttribute("uv",new Ze(h,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.innerRadius,e.outerRadius,e.thetaSegments,e.phiSegments,e.thetaStart,e.thetaLength)}};var Di=class i extends Lt{constructor(e=1,t=32,n=16,s=0,r=Math.PI*2,o=0,l=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:s,phiLength:r,thetaStart:o,thetaLength:l},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let a=Math.min(o+l,Math.PI),c=0,h=[],u=new N,d=new N,f=[],p=[],_=[],m=[];for(let g=0;g<=n;g++){let y=[],T=g/n,M=o+T*l,S=e*Math.cos(M),b=Math.sqrt(e*e-S*S),x=0;g===0&&o===0?x=.5/t:g===n&&a===Math.PI&&(x=-.5/t);for(let w=0;w<=t;w++){let L=w/t,C=s+L*r;u.x=-b*Math.cos(C),u.y=S,u.z=b*Math.sin(C),p.push(u.x,u.y,u.z),d.copy(u).normalize(),_.push(d.x,d.y,d.z),m.push(L+x,1-T),y.push(c++)}h.push(y)}for(let g=0;g<n;g++)for(let y=0;y<t;y++){let T=h[g][y+1],M=h[g][y],S=h[g+1][y],b=h[g+1][y+1];(g!==0||o>0)&&f.push(T,M,b),(g!==n-1||a<Math.PI)&&f.push(M,S,b)}this.setIndex(f),this.setAttribute("position",new Ze(p,3)),this.setAttribute("normal",new Ze(_,3)),this.setAttribute("uv",new Ze(m,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};var to=class i extends Lt{constructor(e=1,t=.4,n=12,s=48,r=Math.PI*2,o=0,l=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:e,tube:t,radialSegments:n,tubularSegments:s,arc:r,thetaStart:o,thetaLength:l},n=Math.floor(n),s=Math.floor(s);let a=[],c=[],h=[],u=[],d=new N,f=new N,p=new N;for(let _=0;_<=n;_++){let m=o+_/n*l;for(let g=0;g<=s;g++){let y=g/s*r;f.x=(e+t*Math.cos(m))*Math.cos(y),f.y=(e+t*Math.cos(m))*Math.sin(y),f.z=t*Math.sin(m),c.push(f.x,f.y,f.z),d.x=e*Math.cos(y),d.y=e*Math.sin(y),p.subVectors(f,d).normalize(),h.push(p.x,p.y,p.z),u.push(g/s),u.push(_/n)}}for(let _=1;_<=n;_++)for(let m=1;m<=s;m++){let g=(s+1)*_+m-1,y=(s+1)*(_-1)+m-1,T=(s+1)*(_-1)+m,M=(s+1)*_+m;a.push(g,y,M),a.push(y,T,M)}this.setIndex(a),this.setAttribute("position",new Ze(c,3)),this.setAttribute("normal",new Ze(h,3)),this.setAttribute("uv",new Ze(u,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.tube,e.radialSegments,e.tubularSegments,e.arc,e.thetaStart,e.thetaLength)}};var Ma=class i extends Lt{constructor(e=new er(new N(-1,-1,0),new N(-1,1,0),new N(1,1,0)),t=64,n=1,s=8,r=!1){super(),this.type="TubeGeometry",this.parameters={path:e,tubularSegments:t,radius:n,radialSegments:s,closed:r};let o=e.computeFrenetFrames(t,r);this.tangents=o.tangents,this.normals=o.normals,this.binormals=o.binormals;let l=new N,a=new N,c=new ne,h=new N,u=[],d=[],f=[],p=[];_(),this.setIndex(p),this.setAttribute("position",new Ze(u,3)),this.setAttribute("normal",new Ze(d,3)),this.setAttribute("uv",new Ze(f,2));function _(){for(let T=0;T<t;T++)m(T);m(r===!1?t:0),y(),g()}function m(T){h=e.getPointAt(T/t,h);let M=o.normals[T],S=o.binormals[T];for(let b=0;b<=s;b++){let x=b/s*Math.PI*2,w=Math.sin(x),L=-Math.cos(x);a.x=L*M.x+w*S.x,a.y=L*M.y+w*S.y,a.z=L*M.z+w*S.z,a.normalize(),d.push(a.x,a.y,a.z),l.x=h.x+n*a.x,l.y=h.y+n*a.y,l.z=h.z+n*a.z,u.push(l.x,l.y,l.z)}}function g(){for(let T=1;T<=t;T++)for(let M=1;M<=s;M++){let S=(s+1)*(T-1)+(M-1),b=(s+1)*T+(M-1),x=(s+1)*T+M,w=(s+1)*(T-1)+M;p.push(S,b,w),p.push(b,x,w)}}function y(){for(let T=0;T<=t;T++)for(let M=0;M<=s;M++)c.x=T/t,c.y=M/s,f.push(c.x,c.y)}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this.tangents=e.tangents,this.normals=e.normals,this.binormals=e.binormals,this}toJSON(){let e=super.toJSON();return e.path=this.parameters.path.toJSON(),e}static fromJSON(e){return new i(new pc[e.path.type]().fromJSON(e.path),e.tubularSegments,e.radius,e.radialSegments,e.closed)}};function cr(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let s=i[t][n];if(wm(s))s.isRenderTargetTexture?(Ne("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=s.clone();else if(Array.isArray(s))if(wm(s[0])){let r=[];for(let o=0,l=s.length;o<l;o++)r[o]=s[o].clone();e[t][n]=r}else e[t][n]=s.slice();else e[t][n]=s}}return e}function wn(i){let e={};for(let t=0;t<i.length;t++){let n=cr(i[t]);for(let s in n)e[s]=n[s]}return e}function wm(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function pv(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function wd(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:ct.workingColorSpace}var yg={clone:cr,merge:wn},mv=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,gv=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Yn=class extends Un{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=mv,this.fragmentShader=gv,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=cr(e.uniforms),this.uniformsGroups=pv(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let s in this.uniforms){let o=this.uniforms[s].value;o&&o.isTexture?t.uniforms[s]={type:"t",value:o.toJSON(e).uuid}:o&&o.isColor?t.uniforms[s]={type:"c",value:o.getHex()}:o&&o.isVector2?t.uniforms[s]={type:"v2",value:o.toArray()}:o&&o.isVector3?t.uniforms[s]={type:"v3",value:o.toArray()}:o&&o.isVector4?t.uniforms[s]={type:"v4",value:o.toArray()}:o&&o.isMatrix3?t.uniforms[s]={type:"m3",value:o.toArray()}:o&&o.isMatrix4?t.uniforms[s]={type:"m4",value:o.toArray()}:t.uniforms[s]={value:o}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let s=e.uniforms[n];switch(this.uniforms[n]={},s.type){case"t":this.uniforms[n].value=t[s.value]||null;break;case"c":this.uniforms[n].value=new Oe().setHex(s.value);break;case"v2":this.uniforms[n].value=new ne().fromArray(s.value);break;case"v3":this.uniforms[n].value=new N().fromArray(s.value);break;case"v4":this.uniforms[n].value=new st().fromArray(s.value);break;case"m3":this.uniforms[n].value=new Je().fromArray(s.value);break;case"m4":this.uniforms[n].value=new Ge().fromArray(s.value);break;default:this.uniforms[n].value=s.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},gc=class extends Yn{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},ir=class extends Un{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Oe(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Oe(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=hh,this.normalScale=new ne(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new pi,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},In=class extends ir{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new ne(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Oe(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Oe(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Oe(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get reflectivity(){return it(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(e){this.ior=(1+.4*e)/(1-.4*e)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return ei('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){ei('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var xc=class extends Un{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=ig,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},vc=class extends Un{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function ys(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function Ko(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}function xv(i){function e(s,r){return i[s]-i[r]}let t=i.length,n=new Array(t);for(let s=0;s!==t;++s)n[s]=s;return n.sort(e),n}function Tm(i,e,t){let n=i.length,s=new i.constructor(n);for(let r=0,o=0;o!==n;++r){let l=t[r]*e;for(let a=0;a!==e;++a)s[o++]=i[l+a]}return s}function vv(i,e,t,n){let s=1,r=i[0];for(;r!==void 0&&r[n]===void 0;)r=i[s++];if(r===void 0)return;let o=r[n];if(o!==void 0)if(Array.isArray(o))do o=r[n],o!==void 0&&(e.push(r.time),t.push(...o)),r=i[s++];while(r!==void 0);else if(o.toArray!==void 0)do o=r[n],o!==void 0&&(e.push(r.time),o.toArray(t,t.length)),r=i[s++];while(r!==void 0);else do o=r[n],o!==void 0&&(e.push(r.time),t.push(o)),r=i[s++];while(r!==void 0)}var Ui=class{constructor(e,t,n,s){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,s=t[n],r=t[n-1];n:{e:{let o;t:{i:if(!(e<s)){for(let l=n+2;;){if(s===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===l)break;if(r=s,s=t[++n],e<s)break e}o=t.length;break t}if(!(e>=r)){let l=t[1];e<l&&(n=2,r=l);for(let a=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===a)break;if(s=r,r=t[--n-1],e>=r)break e}o=n,n=0;break t}break n}for(;n<o;){let l=n+o>>>1;e<t[l]?o=l:n=l+1}if(s=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,e,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=e*s;for(let o=0;o!==s;++o)t[o]=n[r+o];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},_c=class extends Ui{constructor(e,t,n,s){super(e,t,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Uu,endingEnd:Uu}}intervalChanged_(e,t,n){let s=this.parameterPositions,r=e-2,o=e+1,l=s[r],a=s[o];if(l===void 0)switch(this.getSettings_().endingStart){case Ou:r=e,l=2*t-n;break;case Fu:r=s.length-2,l=t+s[r]-s[r+1];break;default:r=e,l=n}if(a===void 0)switch(this.getSettings_().endingEnd){case Ou:o=e,a=2*n-t;break;case Fu:o=1,a=n+s[1]-s[0];break;default:o=e-1,a=t}let c=(n-t)*.5,h=this.valueSize;this._weightPrev=c/(t-l),this._weightNext=c/(a-n),this._offsetPrev=r*h,this._offsetNext=o*h}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,l=this.valueSize,a=e*l,c=a-l,h=this._offsetPrev,u=this._offsetNext,d=this._weightPrev,f=this._weightNext,p=(n-t)/(s-t),_=p*p,m=_*p,g=-d*m+2*d*_-d*p,y=(1+d)*m+(-1.5-2*d)*_+(-.5+d)*p+1,T=(-1-f)*m+(1.5+f)*_+.5*p,M=f*m-f*_;for(let S=0;S!==l;++S)r[S]=g*o[h+S]+y*o[c+S]+T*o[a+S]+M*o[u+S];return r}},yc=class extends Ui{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,l=this.valueSize,a=e*l,c=a-l,h=(n-t)/(s-t),u=1-h;for(let d=0;d!==l;++d)r[d]=o[c+d]*u+o[a+d]*h;return r}},Mc=class extends Ui{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e){return this.copySampleValue_(e-1)}},bc=class extends Ui{interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,l=this.valueSize,a=e*l,c=a-l,h=this.inTangents,u=this.outTangents;if(!h||!u){let p=(n-t)/(s-t),_=1-p;for(let m=0;m!==l;++m)r[m]=o[c+m]*_+o[a+m]*p;return r}let d=l*2,f=e-1;for(let p=0;p!==l;++p){let _=o[c+p],m=o[a+p],g=f*d+p*2,y=u[g],T=u[g+1],M=e*d+p*2,S=h[M],b=h[M+1],x=yv(n,t,y,S,s);r[p]=Mg(x,_,T,b,m)}return r}};function Mg(i,e,t,n,s){let r=1-i;return r*r*r*e+3*r*r*i*t+3*r*i*i*n+i*i*i*s}function _v(i,e,t,n,s){let r=1-i;return 3*r*r*(t-e)+6*r*i*(n-t)+3*i*i*(s-n)}function yv(i,e,t,n,s){let r=(i-e)/(s-e);for(let o=0;o<8;o++){let l=Mg(r,e,t,n,s)-i;if(Math.abs(l)<1e-10)break;let a=_v(r,e,t,n,s);if(Math.abs(a)<1e-10)break;r=Math.max(0,Math.min(1,r-l/a))}return r}var Fn=class{constructor(e,t,n,s){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=ys(t,this.TimeBufferType),this.values=ys(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:ys(e.times,Array),values:ys(e.values,Array)};let s=e.getInterpolation();s!==e.DefaultInterpolation&&(n.interpolation=s),Ko(e.settings)&&(n.settings={inTangents:ys(e.settings.inTangents,Array),outTangents:ys(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Mc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new yc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new _c(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new bc(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Ws:t=this.InterpolantFactoryMethodDiscrete;break;case Xs:t=this.InterpolantFactoryMethodLinear;break;case Kl:t=this.InterpolantFactoryMethodSmooth;break;case Du:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Ne("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Ws;case this.InterpolantFactoryMethodLinear:return Xs;case this.InterpolantFactoryMethodSmooth:return Kl;case this.InterpolantFactoryMethodBezier:return Du}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]+=e;Ko(this.settings)&&(Em(this.settings.inTangents,e),Em(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,s=t.length;n!==s;++n)t[n]*=e;Ko(this.settings)&&(Am(this.settings.inTangents,e),Am(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,s=n.length,r=0,o=s-1;for(;r!==s&&n[r]<e;)++r;for(;o!==-1&&n[o]>t;)--o;if(++o,r!==0||o!==s){r>=o&&(o=Math.max(o,1),r=o-1);let l=this.getValueSize();this.times=n.slice(r,o),this.values=this.values.slice(r*l,o*l)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(He("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,s=this.values,r=n.length;r===0&&(He("KeyframeTrack: Track is empty.",this),e=!1);let o=null;for(let l=0;l!==r;l++){let a=n[l];if(typeof a=="number"&&isNaN(a)){He("KeyframeTrack: Time is not a valid number.",this,l,a),e=!1;break}if(o!==null&&o>a){He("KeyframeTrack: Out of order keys.",this,l,a,o),e=!1;break}o=a}if(s!==void 0&&rx(s))for(let l=0,a=s.length;l!==a;++l){let c=s[l];if(isNaN(c)){He("KeyframeTrack: Value is not a valid number.",this,l,c),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===Kl,r=e.length-1,o=1;for(let l=1;l<r;++l){let a=!1,c=e[l],h=e[l+1];if(c!==h&&(l!==1||c!==e[0]))if(s)a=!0;else{let u=l*n,d=u-n,f=u+n;for(let p=0;p!==n;++p){let _=t[u+p];if(_!==t[d+p]||_!==t[f+p]){a=!0;break}}}if(a){if(l!==o){e[o]=e[l];let u=l*n,d=o*n;for(let f=0;f!==n;++f)t[d+f]=t[u+f]}++o}}if(r>0){e[o]=e[r];for(let l=r*n,a=o*n,c=0;c!==n;++c)t[a+c]=t[l+c];++o}return o!==e.length?(this.times=e.slice(0,o),this.values=t.slice(0,o*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,s=new n(this.name,e,t);return s.createInterpolant=this.createInterpolant,Ko(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function Em(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]+=e}function Am(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]*=e}Fn.prototype.ValueTypeName="";Fn.prototype.TimeBufferType=Float32Array;Fn.prototype.ValueBufferType=Float32Array;Fn.prototype.DefaultInterpolation=Xs;var ts=class extends Fn{constructor(e,t,n){super(e,t,n)}};ts.prototype.ValueTypeName="bool";ts.prototype.ValueBufferType=Array;ts.prototype.DefaultInterpolation=Ws;ts.prototype.InterpolantFactoryMethodLinear=void 0;ts.prototype.InterpolantFactoryMethodSmooth=void 0;var ba=class extends Fn{constructor(e,t,n,s){super(e,t,n,s)}};ba.prototype.ValueTypeName="color";var ns=class extends Fn{constructor(e,t,n,s){super(e,t,n,s)}};ns.prototype.ValueTypeName="number";var Sc=class extends Ui{constructor(e,t,n,s){super(e,t,n,s)}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,l=this.valueSize,a=(n-t)/(s-t),c=e*l;for(let h=c+l;c!==h;c+=4)tn.slerpFlat(r,0,o,c-l,o,c,a);return r}},is=class extends Fn{constructor(e,t,n,s){super(e,t,n,s)}InterpolantFactoryMethodLinear(e){return new Sc(this.times,this.values,this.getValueSize(),e)}};is.prototype.ValueTypeName="quaternion";is.prototype.InterpolantFactoryMethodSmooth=void 0;var ss=class extends Fn{constructor(e,t,n){super(e,t,n)}};ss.prototype.ValueTypeName="string";ss.prototype.ValueBufferType=Array;ss.prototype.DefaultInterpolation=Ws;ss.prototype.InterpolantFactoryMethodLinear=void 0;ss.prototype.InterpolantFactoryMethodSmooth=void 0;var ws=class extends Fn{constructor(e,t,n,s){super(e,t,n,s)}};ws.prototype.ValueTypeName="vector";var Sa=class{constructor(e="",t=-1,n=[],s=ng){this.name=e,this.tracks=n,this.duration=t,this.blendMode=s,this.uuid=xi(),this.userData={},this.duration<0&&this.resetDuration()}static parse(e){let t=[],n=e.tracks,s=1/(e.fps||1);for(let o=0,l=n.length;o!==l;++o)t.push(bv(n[o]).scale(s));let r=new this(e.name,e.duration,t,e.blendMode);return r.uuid=e.uuid,r.userData=JSON.parse(e.userData||"{}"),r}static toJSON(e){let t=[],n=e.tracks,s={name:e.name,duration:e.duration,tracks:t,uuid:e.uuid,blendMode:e.blendMode,userData:JSON.stringify(e.userData)};for(let r=0,o=n.length;r!==o;++r)t.push(Fn.toJSON(n[r]));return s}static CreateFromMorphTargetSequence(e,t,n,s){let r=t.length,o=[];for(let l=0;l<r;l++){let a=[],c=[];a.push((l+r-1)%r,l,(l+1)%r),c.push(0,1,0);let h=xv(a);a=Tm(a,1,h),c=Tm(c,1,h),!s&&a[0]===0&&(a.push(r),c.push(c[0])),o.push(new ns(".morphTargetInfluences["+t[l].name+"]",a,c).scale(1/n))}return new this(e,-1,o)}static findByName(e,t){let n=e;if(!Array.isArray(e)){let s=e;n=s.geometry&&s.geometry.animations||s.animations}for(let s=0;s<n.length;s++)if(n[s].name===t)return n[s];return null}static CreateClipsFromMorphTargetSequences(e,t,n){let s={},r=/^([\w-]*?)([\d]+)$/;for(let l=0,a=e.length;l<a;l++){let c=e[l],h=c.name.match(r);if(h&&h.length>1){let u=h[1],d=s[u];d||(s[u]=d=[]),d.push(c)}}let o=[];for(let l in s)o.push(this.CreateFromMorphTargetSequence(l,s[l],t,n));return o}resetDuration(){let e=this.tracks,t=0;for(let n=0,s=e.length;n!==s;++n){let r=this.tracks[n];t=Math.max(t,r.times[r.times.length-1])}return this.duration=t,this}trim(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].trim(0,this.duration);return this}validate(){let e=!0;for(let t=0;t<this.tracks.length;t++)e=e&&this.tracks[t].validate();return e}optimize(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].optimize();return this}clone(){let e=[];for(let n=0;n<this.tracks.length;n++)e.push(this.tracks[n].clone());let t=new this.constructor(this.name,this.duration,e,this.blendMode);return t.userData=JSON.parse(JSON.stringify(this.userData)),t}toJSON(){return this.constructor.toJSON(this)}};function Mv(i){switch(i.toLowerCase()){case"scalar":case"double":case"float":case"number":case"integer":return ns;case"vector":case"vector2":case"vector3":case"vector4":return ws;case"color":return ba;case"quaternion":return is;case"bool":case"boolean":return ts;case"string":return ss}throw new Error("THREE.KeyframeTrack: Unsupported typeName: "+i)}function bv(i){if(i.type===void 0)throw new Error("THREE.KeyframeTrack: track type undefined, can not parse");let e=Mv(i.type);if(i.times===void 0){let n=[],s=[];vv(i.keys,n,s,"value"),i.times=n,i.values=s}let t;return e.parse!==void 0?t=e.parse(i):t=new e(i.name,i.times,i.values,i.interpolation),Ko(i.settings)&&(t.settings={inTangents:ys(i.settings.inTangents,Float32Array),outTangents:ys(i.settings.outTangents,Float32Array)}),t}var Ri={enabled:!1,files:{},add:function(i,e){this.enabled!==!1&&(Rm(i)||(this.files[i]=e))},get:function(i){if(this.enabled!==!1&&!Rm(i))return this.files[i]},remove:function(i){delete this.files[i]},clear:function(){this.files={}}};function Rm(i){try{let e=i.slice(i.indexOf(":")+1);return new URL(e).protocol==="blob:"}catch{return!1}}var wc=class{constructor(e,t,n){let s=this,r=!1,o=0,l=0,a,c=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(h){l++,r===!1&&s.onStart!==void 0&&s.onStart(h,o,l),r=!0},this.itemEnd=function(h){o++,s.onProgress!==void 0&&s.onProgress(h,o,l),o===l&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return h=h.normalize("NFC"),a?a(h):h},this.setURLModifier=function(h){return a=h,this},this.addHandler=function(h,u){return c.push(h,u),this},this.removeHandler=function(h){let u=c.indexOf(h);return u!==-1&&c.splice(u,2),this},this.getHandler=function(h){for(let u=0,d=c.length;u<d;u+=2){let f=c[u],p=c[u+1];if(f.global&&(f.lastIndex=0),f.test(h))return p}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},bg=new wc,Oi=class{constructor(e){this.manager=e!==void 0?e:bg,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(s,r){n.load(e,s,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};Oi.DEFAULT_MATERIAL_NAME="__DEFAULT";var ji={},Gu=class extends Error{constructor(e,t){super(e),this.response=t}},no=class extends Oi{constructor(e){super(e),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(e,t,n,s){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=Ri.get(`file:${e}`);if(r!==void 0){this.manager.itemStart(e),setTimeout(()=>{t&&t(r),this.manager.itemEnd(e)},0);return}if(ji[e]!==void 0){ji[e].push({onLoad:t,onProgress:n,onError:s});return}ji[e]=[],ji[e].push({onLoad:t,onProgress:n,onError:s});let o=new Request(e,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",priority:this.priority,cache:this.cache,signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),l=this.mimeType,a=this.responseType;fetch(o).then(c=>{if(c.status===200||c.status===0){if(c.status===0&&Ne("FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||c.body===void 0||c.body.getReader===void 0)return c;let h=ji[e],u=c.body.getReader(),d=c.headers.get("X-File-Size")||c.headers.get("Content-Length"),f=d?parseInt(d):0,p=f!==0,_=0,m=new ReadableStream({start(g){y();function y(){u.read().then(({done:T,value:M})=>{if(T)g.close();else{_+=M.byteLength;let S=new ProgressEvent("progress",{lengthComputable:p,loaded:_,total:f});for(let b=0,x=h.length;b<x;b++){let w=h[b];w.onProgress&&w.onProgress(S)}g.enqueue(M),y()}},T=>{g.error(T)})}}});return new Response(m)}else throw new Gu(`fetch for "${c.url}" responded with ${c.status}: ${c.statusText}`,c)}).then(c=>{switch(a){case"arraybuffer":return c.arrayBuffer();case"blob":return c.blob();case"document":return c.text().then(h=>new DOMParser().parseFromString(h,l));case"json":return c.json();default:if(l==="")return c.text();{let u=/charset="?([^;"\s]*)"?/i.exec(l),d=u&&u[1]?u[1].toLowerCase():void 0,f=new TextDecoder(d);return c.arrayBuffer().then(p=>f.decode(p))}}}).then(c=>{Ri.add(`file:${e}`,c);let h=ji[e];delete ji[e];for(let u=0,d=h.length;u<d;u++){let f=h[u];f.onLoad&&f.onLoad(c)}}).catch(c=>{let h=ji[e];if(h===void 0)throw this.manager.itemError(e),c;delete ji[e];for(let u=0,d=h.length;u<d;u++){let f=h[u];f.onError&&f.onError(c)}this.manager.itemError(e)}).finally(()=>{this.manager.itemEnd(e)}),this.manager.itemStart(e)}setResponseType(e){return this.responseType=e,this}setMimeType(e){return this.mimeType=e,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Nr=new WeakMap,Tc=class extends Oi{constructor(e){super(e)}load(e,t,n,s){this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,o=Ri.get(`image:${e}`);if(o!==void 0){if(o.complete===!0)r.manager.itemStart(e),setTimeout(function(){t&&t(o),r.manager.itemEnd(e)},0);else{let u=Nr.get(o);u===void 0&&(u=[],Nr.set(o,u)),u.push({onLoad:t,onError:s})}return o}let l=zr("img");function a(){h(),t&&t(this);let u=Nr.get(this)||[];for(let d=0;d<u.length;d++){let f=u[d];f.onLoad&&f.onLoad(this)}Nr.delete(this),r.manager.itemEnd(e)}function c(u){h(),s&&s(u),Ri.remove(`image:${e}`);let d=Nr.get(this)||[];for(let f=0;f<d.length;f++){let p=d[f];p.onError&&p.onError(u)}Nr.delete(this),r.manager.itemError(e),r.manager.itemEnd(e)}function h(){l.removeEventListener("load",a,!1),l.removeEventListener("error",c,!1)}return l.addEventListener("load",a,!1),l.addEventListener("error",c,!1),e.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(l.crossOrigin=this.crossOrigin),Ri.add(`image:${e}`,l),r.manager.itemStart(e),l.fetchPriority=this.priority,l.src=e,l}};var sr=class extends Oi{constructor(e){super(e)}load(e,t,n,s){let r=new on,o=new Tc(this.manager);return o.setPriority(this.priority),o.setCache(this.cache),o.setCrossOrigin(this.crossOrigin),o.setPath(this.path),o.load(e,function(l){r.image=l,r.needsUpdate=!0,t!==void 0&&t(r)},n,s),r}},io=class extends $t{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Oe(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}};var Pu=new Ge,Cm=new N,Im=new N,so=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new ne(512,512),this.mapType=Bn,this.map=null,this.mapPass=null,this.matrix=new Ge,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Ss,this._frameExtents=new ne(1,1),this._viewportCount=1,this._viewports=[new st(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;Cm.setFromMatrixPosition(e.matrixWorld),t.position.copy(Cm),Im.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(Im),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,s){Pu.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(Pu,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,o=s?s.z/r.x:1,l=s?s.w/r.y:1,a=s?s.x/r.x:0,c=s?s.y/r.y:0;e.coordinateSystem===Br||e.reversedDepth?t.set(.5*o,0,0,.5*o+a,0,.5*l,0,.5*l+c,0,0,1,0,0,0,0,1):t.set(.5*o,0,0,.5*o+a,0,.5*l,0,.5*l+c,0,0,.5,.5,0,0,0,1),t.multiply(Pu)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},Xl=new N,ql=new tn,Ai=new N,wa=class extends $t{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Ge,this.projectionMatrix=new Ge,this.projectionMatrixInverse=new Ge,this.coordinateSystem=Qn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(Xl,ql,Ai),Ai.x===1&&Ai.y===1&&Ai.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Xl,ql,Ai.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let s=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(Xl,ql,Ai),Ai.x===1&&Ai.y===1&&Ai.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Xl,ql,Ai.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},_s=new N,Pm=new ne,Lm=new ne,en=class extends wa{constructor(e=50,t=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=qs*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan($o*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return qs*2*Math.atan(Math.tan($o*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){_s.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(_s.x,_s.y).multiplyScalar(-e/_s.z),_s.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(_s.x,_s.y).multiplyScalar(-e/_s.z)}getViewSize(e,t){return this.getViewBounds(e,Pm,Lm),t.subVectors(Lm,Pm)}setViewOffset(e,t,n,s,r,o){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan($o*.5*this.fov)/this.zoom,n=2*t,s=this.aspect*n,r=-.5*s,o=this.view;if(this.view!==null&&this.view.enabled){let a=o.fullWidth,c=o.fullHeight;r+=o.offsetX*s/a,t-=o.offsetY*n/c,s*=o.width/a,n*=o.height/c}let l=this.filmOffset;l!==0&&(r+=e*l/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},Vu=class extends so{constructor(){super(new en(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(e){let t=this.camera,n=qs*2*e.angle*this.focus,s=this.mapSize.width/this.mapSize.height*this.aspect,r=e.distance||t.far;(n!==t.fov||s!==t.aspect||r!==t.far)&&(t.fov=n,t.aspect=s,t.far=r,t.updateProjectionMatrix()),super.updateMatrices(e)}copy(e){return super.copy(e),this.focus=e.focus,this.aspect=e.aspect,this}toJSON(){let e=super.toJSON();return e.focus=this.focus,e.aspect=this.aspect,e}},Ta=class extends io{constructor(e,t,n=0,s=Math.PI/3,r=0,o=2){super(e,t),this.isSpotLight=!0,this.type="SpotLight",this.position.copy($t.DEFAULT_UP),this.updateMatrix(),this.target=new $t,this.distance=n,this.angle=s,this.penumbra=r,this.decay=o,this.map=null,this.shadow=new Vu}get power(){return this.intensity*Math.PI}set power(e){this.intensity=e/Math.PI}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.angle=e.angle,this.penumbra=e.penumbra,this.decay=e.decay,this.target=e.target.clone(),this.map=e.map,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.angle=this.angle,t.object.decay=this.decay,t.object.penumbra=this.penumbra,t.object.target=this.target.uuid,this.map&&this.map.isTexture&&(t.object.map=this.map.toJSON(e).uuid),t.object.shadow=this.shadow.toJSON(),t}},Wu=class extends so{constructor(){super(new en(90,1,.5,500)),this.isPointLightShadow=!0}},Ea=class extends io{constructor(e,t,n=0,s=2){super(e,t),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=s,this.shadow=new Wu}get power(){return this.intensity*4*Math.PI}set power(e){this.intensity=e/(4*Math.PI)}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.decay=e.decay,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.decay=this.decay,t.object.shadow=this.shadow.toJSON(),t}},rs=class extends wa{constructor(e=-1,t=1,n=1,s=-1,r=.1,o=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=s,this.near=r,this.far=o,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,s,r,o){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=o,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-e,o=n+e,l=s+t,a=s-t;if(this.view!==null&&this.view.enabled){let c=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=c*this.view.offsetX,o=r+c*this.view.width,l-=h*this.view.offsetY,a=l-h*this.view.height}this.projectionMatrix.makeOrthographic(r,o,l,a,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},Xu=class extends so{constructor(){super(new rs(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},Aa=class extends io{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy($t.DEFAULT_UP),this.updateMatrix(),this.target=new $t,this.shadow=new Xu}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var os=class{static extractUrlBase(e){let t=e.lastIndexOf("/");return t===-1?"./":e.slice(0,t+1)}static resolveURL(e,t){return typeof e!="string"||e===""?"":(/^https?:\/\//i.test(t)&&/^\//.test(e)&&(t=t.replace(/(^https?:\/\/[^\/]+).*/i,"$1")),/^(https?:)?\/\//i.test(e)||/^data:.*,.*$/i.test(e)||/^blob:.*$/i.test(e)?e:t+e)}};var Lu=new WeakMap,Ra=class extends Oi{constructor(e){super(e),this.isImageBitmapLoader=!0,typeof createImageBitmap>"u"&&Ne("ImageBitmapLoader: createImageBitmap() not supported."),typeof fetch>"u"&&Ne("ImageBitmapLoader: fetch() not supported."),this.options={premultiplyAlpha:"none"},this._abortController=new AbortController}setOptions(e){return this.options=e,this}load(e,t,n,s){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,o=Ri.get(`image-bitmap:${e}`);if(o!==void 0){if(r.manager.itemStart(e),o.then){o.then(c=>{Lu.has(o)===!0?(s&&s(Lu.get(o)),r.manager.itemError(e),r.manager.itemEnd(e)):(t&&t(c),r.manager.itemEnd(e))});return}setTimeout(function(){t&&t(o),r.manager.itemEnd(e)},0);return}let l={};l.credentials=this.withCredentials||this.crossOrigin!=="anonymous"?"include":"same-origin",l.headers=this.requestHeader,l.priority=this.priority,l.cache=this.cache,l.signal=typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal;let a=fetch(e,l).then(function(c){return c.blob()}).then(function(c){return createImageBitmap(c,Object.assign({},r.options,{colorSpaceConversion:"none"}))}).then(function(c){return Ri.add(`image-bitmap:${e}`,c),t&&t(c),r.manager.itemEnd(e),c}).catch(function(c){s&&s(c),Lu.set(a,c),Ri.remove(`image-bitmap:${e}`),r.manager.itemError(e),r.manager.itemEnd(e)});Ri.add(`image-bitmap:${e}`,a),r.manager.itemStart(e)}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Dr=-90,Ur=1,ro=class extends $t{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new en(Dr,Ur,e,t);s.layers=this.layers,this.add(s);let r=new en(Dr,Ur,e,t);r.layers=this.layers,this.add(r);let o=new en(Dr,Ur,e,t);o.layers=this.layers,this.add(o);let l=new en(Dr,Ur,e,t);l.layers=this.layers,this.add(l);let a=new en(Dr,Ur,e,t);a.layers=this.layers,this.add(a);let c=new en(Dr,Ur,e,t);c.layers=this.layers,this.add(c)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,s,r,o,l,a]=t;for(let c of t)this.remove(c);if(e===Qn)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),o.up.set(0,0,1),o.lookAt(0,-1,0),l.up.set(0,1,0),l.lookAt(0,0,1),a.up.set(0,1,0),a.lookAt(0,0,-1);else if(e===Br)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),o.up.set(0,0,-1),o.lookAt(0,-1,0),l.up.set(0,-1,0),l.lookAt(0,0,1),a.up.set(0,-1,0),a.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let c of t)this.add(c),c.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,o,l,a,c,h]=this.children,u=e.getRenderTarget(),d=e.getActiveCubeFace(),f=e.getActiveMipmapLevel(),p=e.xr.enabled;e.xr.enabled=!1;let _=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let m=!1;e.isWebGLRenderer===!0?m=e.state.buffers.depth.getReversed():m=e.reversedDepthBuffer,e.setRenderTarget(n,0,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,2,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),e.setRenderTarget(n,3,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,a),e.setRenderTarget(n,4,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),n.texture.mipmapsAutoUpdate=_,e.setRenderTarget(n,5,s),m&&e.autoClear===!1&&e.clearDepth(),e.render(t,h),e.setRenderTarget(u,d,f),e.xr.enabled=p,n.texture.needsPMREMUpdate=!0}},Ec=class extends en{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var Td="\\[\\]\\.:\\/",Sv=new RegExp("["+Td+"]","g"),Ed="[^"+Td+"]",wv="[^"+Td.replace("\\.","")+"]",Tv=/((?:WC+[\/:])*)/.source.replace("WC",Ed),Ev=/(WCOD+)?/.source.replace("WCOD",wv),Av=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Ed),Rv=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Ed),Cv=new RegExp("^"+Tv+Ev+Av+Rv+"$"),Iv=["material","materials","bones","map"],Yl=["__proto__","constructor","prototype"],qu=class{constructor(e,t,n){let s=n||Ut.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,s)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Ut=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(Sv,"")}static parseTrackName(e){let t=Cv.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);Iv.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let o=0;o<r.length;o++){let l=r[o];if(l.name===t||l.uuid===t)return l;let a=n(l.children);if(a)return a}return null},s=n(e.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)e[t++]=n[s]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,s=t.propertyName,r=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Ne("PropertyBinding: No target node found for track: "+this.path+".");return}if(Yl.includes(n)||Yl.includes(t.objectIndex)||Yl.includes(s)||Yl.includes(r)){He("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let c=t.objectIndex;switch(n){case"materials":if(!e.material){He("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){He("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){He("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let h=0;h<e.length;h++)if(e[h].name===c){c=h;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){He("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){He("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){He("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(c!==void 0){if(e[c]===void 0){He("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[c]}}let o=e[s];if(o===void 0){let c=t.nodeName;He("PropertyBinding: Trying to update property for track: "+c+"."+s+" but it wasn't found.",e);return}let l=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?l=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(l=this.Versioning.MatrixWorldNeedsUpdate);let a=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!e.geometry){He("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){He("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}if(o[r]===void 0){He("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}a=this.BindingType.ArrayElement,this.resolvedProperty=o,this.propertyIndex=r}else o.fromArray!==void 0&&o.toArray!==void 0?(a=this.BindingType.HasFromToArray,this.resolvedProperty=o):Array.isArray(o)?(a=this.BindingType.EntireArray,this.resolvedProperty=o):this.propertyName=s;this.getValue=this.GetterByBindingType[a],this.setValue=this.SetterByBindingTypeAndVersioning[a][l]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Ut.Composite=qu;Ut.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Ut.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Ut.prototype.GetterByBindingType=[Ut.prototype._getValue_direct,Ut.prototype._getValue_array,Ut.prototype._getValue_arrayElement,Ut.prototype._getValue_toArray];Ut.prototype.SetterByBindingTypeAndVersioning=[[Ut.prototype._setValue_direct,Ut.prototype._setValue_direct_setNeedsUpdate,Ut.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Ut.prototype._setValue_array,Ut.prototype._setValue_array_setNeedsUpdate,Ut.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Ut.prototype._setValue_arrayElement,Ut.prototype._setValue_arrayElement_setNeedsUpdate,Ut.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Ut.prototype._setValue_fromArray,Ut.prototype._setValue_fromArray_setNeedsUpdate,Ut.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var O1=new Float32Array(1);var Nm=new Ge,rr=class{constructor(e,t,n=0,s=1/0){this.ray=new bs(e,t),this.near=n,this.far=s,this.camera=null,this.layers=new Vr,this.params={Mesh:{},Line:{threshold:1},LOD:{},Points:{threshold:1},Sprite:{}}}set(e,t){this.ray.set(e,t)}setFromCamera(e,t){t.isPerspectiveCamera?(this.ray.origin.setFromMatrixPosition(t.matrixWorld),this.ray.direction.set(e.x,e.y,.5).unproject(t).sub(this.ray.origin).normalize(),this.camera=t):t.isOrthographicCamera?(this.ray.origin.set(e.x,e.y,t.projectionMatrix.elements[14]).unproject(t),this.ray.direction.set(0,0,-1).transformDirection(t.matrixWorld),this.camera=t):He("Raycaster: Unsupported camera type: "+t.type)}setFromXRController(e){return Nm.identity().extractRotation(e.matrixWorld),this.ray.origin.setFromMatrixPosition(e.matrixWorld),this.ray.direction.set(0,0,-1).applyMatrix4(Nm),this}intersectObject(e,t=!0,n=[]){return Yu(e,this,n,t),n.sort(Dm),n}intersectObjects(e,t=!0,n=[]){for(let s=0,r=e.length;s<r;s++)Yu(e[s],this,n,t);return n.sort(Dm),n}};function Dm(i,e){return i.distance-e.distance}function Yu(i,e,t,n){let s=!0;if(i.layers.test(e.layers)&&i.raycast(e,t)===!1&&(s=!1),s===!0&&n===!0){let r=i.children;for(let o=0,l=r.length;o<l;o++)Yu(r[o],e,t,!0)}}var Ku=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,s){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,s)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,s){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=s,this}};function Ad(i,e,t,n){let s=Pv(n);switch(t){case dd:return i*e;case ho:return i*e/s.components*s.byteLength;case Pc:return i*e/s.components*s.byteLength;case Es:return i*e*2/s.components*s.byteLength;case Lc:return i*e*2/s.components*s.byteLength;case fd:return i*e*3/s.components*s.byteLength;case ti:return i*e*4/s.components*s.byteLength;case Nc:return i*e*4/s.components*s.byteLength;case Fa:case ka:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Ba:case za:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Uc:case Fc:return Math.max(i,16)*Math.max(e,8)/4;case Dc:case Oc:return Math.max(i,8)*Math.max(e,8)/2;case kc:case Bc:case Hc:case Gc:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case zc:case Ha:case Vc:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Wc:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case Xc:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case qc:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case Yc:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case Kc:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case $c:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case Zc:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case Jc:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case jc:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case Qc:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case eh:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case th:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case nh:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case ih:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case sh:case rh:case oh:return Math.ceil(i/4)*Math.ceil(e/4)*16;case ah:case lh:return Math.ceil(i/4)*Math.ceil(e/4)*8;case Ga:case ch:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function Pv(i){switch(i){case Bn:case ld:return{byteLength:1,components:1};case co:case cd:case Kn:return{byteLength:2,components:1};case Cc:case Ic:return{byteLength:2,components:4};case gi:case Rc:case mn:return{byteLength:4,components:1};case hd:case ud:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Ne("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Wg(){let i=null,e=!1,t=null,n=null;function s(r,o){n=i.requestAnimationFrame(s),t(r,o)}return{start:function(){e!==!0&&t!==null&&i!==null&&(n=i.requestAnimationFrame(s),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){i=r}}}function Nv(i){let e=new WeakMap;function t(a,c){let h=a.array,u=a.usage,d=h.byteLength,f=i.createBuffer();i.bindBuffer(c,f),i.bufferData(c,h,u),a.onUploadCallback();let p;if(h instanceof Float32Array)p=i.FLOAT;else if(typeof Float16Array<"u"&&h instanceof Float16Array)p=i.HALF_FLOAT;else if(h instanceof Uint16Array)p=i.UNSIGNED_SHORT;else if(h instanceof Int16Array)p=i.SHORT;else if(h instanceof Uint32Array)p=i.UNSIGNED_INT;else if(h instanceof Int32Array)p=i.INT;else if(h instanceof Int8Array)p=i.BYTE;else if(h instanceof Uint8Array)p=i.UNSIGNED_BYTE;else if(h instanceof Uint8ClampedArray)p=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+h);return{buffer:f,type:p,bytesPerElement:h.BYTES_PER_ELEMENT,version:a.version,size:d}}function n(a,c,h){let u=c.array,d=c.updateRanges;if(i.bindBuffer(h,a),d.length===0)i.bufferSubData(h,0,u);else{d.sort(s);let f=0;for(let p=1;p<d.length;p++){let _=d[f],m=d[p];m.start<=_.start+_.count+1?_.count=Math.max(_.count,m.start+m.count-_.start):(++f,d[f]=m)}d.length=f+1;for(let p=0,_=d.length;p<_;p++){let m=d[p];i.bufferSubData(h,m.start*u.BYTES_PER_ELEMENT,u,m.start,m.count)}c.clearUpdateRanges()}c.onUploadCallback()}function s(a,c){return a.start-c.start}function r(a){return a.isInterleavedBufferAttribute&&(a=a.data),e.get(a)}function o(a){a.isInterleavedBufferAttribute&&(a=a.data);let c=e.get(a);c&&(i.deleteBuffer(c.buffer),e.delete(a))}function l(a,c){if(a.isInterleavedBufferAttribute&&(a=a.data),a.isGLBufferAttribute){let u=e.get(a);(!u||u.version<a.version)&&e.set(a,{buffer:a.buffer,type:a.type,bytesPerElement:a.elementSize,version:a.version});return}let h=e.get(a);if(h===void 0)e.set(a,t(a,c));else if(h.version<a.version){if(h.size!==a.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(h.buffer,a,c),h.version=a.version}}return{get:r,remove:o,update:l}}var Dv=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Uv=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,Ov=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,Fv=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,kv=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Bv=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,zv=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,Hv=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Gv=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,Vv=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Wv=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,Xv=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,qv=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,Yv=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,Kv=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,$v=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,Zv=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Jv=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,jv=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Qv=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,e_=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,t_=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,n_=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,i_=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,s_=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,r_=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,o_=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,a_=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,l_=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,c_="gl_FragColor = linearToOutputTexel( gl_FragColor );",h_=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,u_=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,d_=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,f_=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,p_=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,m_=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,g_=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,x_=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,v_=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,__=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,y_=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,M_=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,b_=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,S_=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,w_=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,T_=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,E_=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,A_=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,R_=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,C_=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,I_=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,P_=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,L_=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,N_=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,D_=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,U_=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,O_=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,F_=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,k_=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,B_=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,z_=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,H_=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,G_=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,V_=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,W_=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,X_=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,q_=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Y_=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,K_=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,$_=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,Z_=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,J_=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,j_=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Q_=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,ey=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,ty=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,ny=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,iy=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,sy=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,ry=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,oy=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,ay=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,ly=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,cy=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,hy=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,uy=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,dy=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,fy=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,py=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,my=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,gy=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,xy=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,vy=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,_y=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,yy=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,My=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,by=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,Sy=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,wy=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Ty=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,Ey=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Ay=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Ry=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Cy=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Iy=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Py=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Ly=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Ny=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,Dy=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Uy=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Oy=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Fy=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,ky=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,By=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,zy=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Hy=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Gy=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,Vy=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Wy=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Xy=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,qy=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Yy=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,Ky=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,$y=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Zy=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Jy=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,jy=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Qy=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,eM=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,tM=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,nM=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,iM=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,sM=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,rM=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,oM=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,aM=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,lM=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,cM=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,hM=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,uM=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,dM=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,at={alphahash_fragment:Dv,alphahash_pars_fragment:Uv,alphamap_fragment:Ov,alphamap_pars_fragment:Fv,alphatest_fragment:kv,alphatest_pars_fragment:Bv,aomap_fragment:zv,aomap_pars_fragment:Hv,batching_pars_vertex:Gv,batching_vertex:Vv,begin_vertex:Wv,beginnormal_vertex:Xv,bsdfs:qv,iridescence_fragment:Yv,bumpmap_pars_fragment:Kv,clipping_planes_fragment:$v,clipping_planes_pars_fragment:Zv,clipping_planes_pars_vertex:Jv,clipping_planes_vertex:jv,color_fragment:Qv,color_pars_fragment:e_,color_pars_vertex:t_,color_vertex:n_,common:i_,defaultnormal_vertex:s_,displacementmap_pars_vertex:r_,displacementmap_vertex:o_,emissivemap_fragment:a_,emissivemap_pars_fragment:l_,colorspace_fragment:c_,colorspace_pars_fragment:h_,envmap_fragment:u_,envmap_common_pars_fragment:d_,envmap_pars_fragment:f_,envmap_pars_vertex:p_,envmap_physical_pars_fragment:T_,envmap_vertex:m_,fog_vertex:g_,fog_pars_vertex:x_,fog_fragment:v_,fog_pars_fragment:__,gradientmap_pars_fragment:y_,lightmap_pars_fragment:M_,lights_lambert_fragment:b_,lights_lambert_pars_fragment:S_,lights_pars_begin:w_,lights_toon_fragment:E_,lights_toon_pars_fragment:A_,lights_phong_fragment:R_,lights_phong_pars_fragment:C_,lights_physical_fragment:I_,lights_physical_pars_fragment:P_,lights_fragment_begin:L_,lights_fragment_maps:N_,lights_fragment_end:D_,lightprobes_pars_fragment:U_,logdepthbuf_fragment:O_,logdepthbuf_pars_fragment:F_,logdepthbuf_pars_vertex:k_,logdepthbuf_vertex:B_,map_fragment:z_,map_pars_fragment:H_,map_particle_fragment:G_,map_particle_pars_fragment:V_,metalnessmap_fragment:W_,metalnessmap_pars_fragment:X_,morphinstance_vertex:q_,morphcolor_vertex:Y_,morphnormal_vertex:K_,morphtarget_pars_vertex:$_,morphtarget_vertex:Z_,normal_fragment_begin:J_,normal_fragment_maps:j_,normal_pars_fragment:Q_,normal_pars_vertex:ey,normal_vertex:ty,normalmap_pars_fragment:ny,clearcoat_normal_fragment_begin:iy,clearcoat_normal_fragment_maps:sy,clearcoat_pars_fragment:ry,iridescence_pars_fragment:oy,opaque_fragment:ay,packing:ly,premultiplied_alpha_fragment:cy,project_vertex:hy,dithering_fragment:uy,dithering_pars_fragment:dy,roughnessmap_fragment:fy,roughnessmap_pars_fragment:py,shadowmap_pars_fragment:my,shadowmap_pars_vertex:gy,shadowmap_vertex:xy,shadowmask_pars_fragment:vy,skinbase_vertex:_y,skinning_pars_vertex:yy,skinning_vertex:My,skinnormal_vertex:by,specularmap_fragment:Sy,specularmap_pars_fragment:wy,tonemapping_fragment:Ty,tonemapping_pars_fragment:Ey,transmission_fragment:Ay,transmission_pars_fragment:Ry,uv_pars_fragment:Cy,uv_pars_vertex:Iy,uv_vertex:Py,worldpos_vertex:Ly,background_vert:Ny,background_frag:Dy,backgroundCube_vert:Uy,backgroundCube_frag:Oy,cube_vert:Fy,cube_frag:ky,depth_vert:By,depth_frag:zy,distance_vert:Hy,distance_frag:Gy,equirect_vert:Vy,equirect_frag:Wy,linedashed_vert:Xy,linedashed_frag:qy,meshbasic_vert:Yy,meshbasic_frag:Ky,meshlambert_vert:$y,meshlambert_frag:Zy,meshmatcap_vert:Jy,meshmatcap_frag:jy,meshnormal_vert:Qy,meshnormal_frag:eM,meshphong_vert:tM,meshphong_frag:nM,meshphysical_vert:iM,meshphysical_frag:sM,meshtoon_vert:rM,meshtoon_frag:oM,points_vert:aM,points_frag:lM,shadow_vert:cM,shadow_frag:hM,sprite_vert:uM,sprite_frag:dM},Ya=class extends bn{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},s=[n,n,n,n,n,n];this.texture=new aa(s),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new Jr(5,5,5),r=new Yn({name:"CubemapFromEquirect",uniforms:cr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:pn,blending:or});r.uniforms.tEquirect.value=t;let o=new tt(s,r),l=t.minFilter;return t.minFilter===Bi&&(t.minFilter=Yt),new ro(1,10,this).update(e,o),t.minFilter=l,o.geometry.dispose(),o.material.dispose(),this}clear(e,t=!0,n=!0,s=!0){let r=e.getRenderTarget();for(let o=0;o<6;o++)e.setRenderTarget(this,o),e.clear(t,n,s);e.setRenderTarget(r)}},mh=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new ro(1,10,null),this._boxMesh=new tt(new Jr(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===as||e.mapping===Ts?(this._cubemapMaterial===null&&(this._cubemapMaterial=wg(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=Sg(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let s=this._boxMesh,r=this._cubeCamera;s.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let o=e.width>>t;e.viewport.set(0,0,o,o),r.update(this._renderer,s),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=wg(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Sg(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function gh(i,e,t){return new Ya(i,{minFilter:Bi,generateMipmaps:e,type:Kn,colorSpace:fn,depthBuffer:t})}function mo(i,e,t){return new Yn({name:i,uniforms:e,vertexShader:at.cube_vert,fragmentShader:t,side:pn,blending:or,depthTest:!1,depthWrite:!1})}function Sg(i){return mo(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function wg(i){return mo(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var fM=256,Tg=256,pM=512,Id=class{constructor(e){this._cubeMapGenerator=new mh(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let s=t*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,o=Math.min(Math.max(Wa(6/r),16),fM),l=Math.min(2*o,Tg),a=2/l,c=2/o,h=Math.max(Math.sqrt(Math.max(r*r-c*c/3-a*a/6,0)),.25*c);n!==null&&n.width!==o&&(n.dispose(),n=null),n===null&&(n=gh(o,!1,!1),n.texture.minFilter=Yt);let u=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=mM());let d=this._blurMaterial.uniforms;return d.envMap.value=u.texture,d.falloff.value=-.5/(h*h),d.level.value=Math.log2(u.width/l),d.sourceSize.value=l,d.radius.value=o>16?Math.ceil(4*h/a):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,s=e.mapping===as||e.mapping===Ts?t[0].width||t[0].image.width:t.width/8,r=Math.min(Math.max(Wa(s),Tg),pM);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=gh(r,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function mM(){return mo("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var be={common:{diffuse:{value:new Oe(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Je},alphaMap:{value:null},alphaMapTransform:{value:new Je},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Je}},envmap:{envMap:{value:null},envMapRotation:{value:new Je},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Je}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Je}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Je},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Je},normalScale:{value:new ne(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Je},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Je}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Je}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Je}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Oe(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Oe(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Je},alphaTest:{value:0},uvTransform:{value:new Je}},sprite:{diffuse:{value:new Oe(16777215)},opacity:{value:1},center:{value:new ne(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Je},alphaMap:{value:null},alphaMapTransform:{value:new Je},alphaTest:{value:0}}},Gi={basic:{uniforms:wn([be.common,be.specularmap,be.envmap,be.aomap,be.lightmap,be.fog]),vertexShader:at.meshbasic_vert,fragmentShader:at.meshbasic_frag},lambert:{uniforms:wn([be.common,be.specularmap,be.envmap,be.aomap,be.lightmap,be.emissivemap,be.bumpmap,be.normalmap,be.displacementmap,be.fog,be.lights,{emissive:{value:new Oe(0)},envMapIntensity:{value:1}}]),vertexShader:at.meshlambert_vert,fragmentShader:at.meshlambert_frag},phong:{uniforms:wn([be.common,be.specularmap,be.envmap,be.aomap,be.lightmap,be.emissivemap,be.bumpmap,be.normalmap,be.displacementmap,be.fog,be.lights,{emissive:{value:new Oe(0)},specular:{value:new Oe(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:at.meshphong_vert,fragmentShader:at.meshphong_frag},standard:{uniforms:wn([be.common,be.envmap,be.aomap,be.lightmap,be.emissivemap,be.bumpmap,be.normalmap,be.displacementmap,be.roughnessmap,be.metalnessmap,be.fog,be.lights,{emissive:{value:new Oe(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:at.meshphysical_vert,fragmentShader:at.meshphysical_frag},toon:{uniforms:wn([be.common,be.aomap,be.lightmap,be.emissivemap,be.bumpmap,be.normalmap,be.displacementmap,be.gradientmap,be.fog,be.lights,{emissive:{value:new Oe(0)}}]),vertexShader:at.meshtoon_vert,fragmentShader:at.meshtoon_frag},matcap:{uniforms:wn([be.common,be.bumpmap,be.normalmap,be.displacementmap,be.fog,{matcap:{value:null}}]),vertexShader:at.meshmatcap_vert,fragmentShader:at.meshmatcap_frag},points:{uniforms:wn([be.points,be.fog]),vertexShader:at.points_vert,fragmentShader:at.points_frag},dashed:{uniforms:wn([be.common,be.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:at.linedashed_vert,fragmentShader:at.linedashed_frag},depth:{uniforms:wn([be.common,be.displacementmap]),vertexShader:at.depth_vert,fragmentShader:at.depth_frag},normal:{uniforms:wn([be.common,be.bumpmap,be.normalmap,be.displacementmap,{opacity:{value:1}}]),vertexShader:at.meshnormal_vert,fragmentShader:at.meshnormal_frag},sprite:{uniforms:wn([be.sprite,be.fog]),vertexShader:at.sprite_vert,fragmentShader:at.sprite_frag},background:{uniforms:{uvTransform:{value:new Je},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:at.background_vert,fragmentShader:at.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Je}},vertexShader:at.backgroundCube_vert,fragmentShader:at.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:at.cube_vert,fragmentShader:at.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:at.equirect_vert,fragmentShader:at.equirect_frag},distance:{uniforms:wn([be.common,be.displacementmap,{referencePosition:{value:new N},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:at.distance_vert,fragmentShader:at.distance_frag},shadow:{uniforms:wn([be.lights,be.fog,{color:{value:new Oe(0)},opacity:{value:1}}]),vertexShader:at.shadow_vert,fragmentShader:at.shadow_frag}};Gi.physical={uniforms:wn([Gi.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Je},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Je},clearcoatNormalScale:{value:new ne(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Je},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Je},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Je},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Je},sheen:{value:0},sheenColor:{value:new Oe(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Je},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Je},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Je},transmissionSamplerSize:{value:new ne},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Je},attenuationDistance:{value:0},attenuationColor:{value:new Oe(0)},specularColor:{value:new Oe(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Je},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Je},anisotropyVector:{value:new ne},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Je}}]),vertexShader:at.meshphysical_vert,fragmentShader:at.meshphysical_frag};var fh={r:0,b:0,g:0},gM=new Ge,Xg=new Je;Xg.set(-1,0,0,0,1,0,0,0,1);function xM(i,e,t,n,s,r){let o=new Oe(0),l=s===!0?0:1,a,c,h=null,u=0,d=null,f=new WeakMap,p=null;function _(S){let b=S.isScene===!0?S.background:null;if(b&&b.isTexture){let x=b.mapping;(x===as||x===Ts||x===Da||x===Ua)&&S.backgroundBlurriness>0&&b.isPMREMTexture===!1?b=m(S):b=e.get(b)}return b}function m(S){let b=S.background,x=f.get(S);x===void 0&&(x={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){x.texture.removeEventListener("dispose",x.onTextureDispose),x.texture=null,x.renderTarget.dispose(),x.renderTarget=null}},f.set(S,x));let w=S.backgroundBlurriness;if(x.texture!==b||x.version!==b.pmremVersion||x.blurriness!==w){let L=b.image;if(!(L&&(b.isCubeTexture===!0?L.length===6&&L.includes(void 0)===!1:L.height>0)))return null;p===null&&(p=new Id(i)),x.renderTarget=p.fromTexture(b,w,x.renderTarget),x.texture!==b&&(x.texture!==null&&x.texture.removeEventListener("dispose",x.onTextureDispose),b.addEventListener("dispose",x.onTextureDispose),x.texture=b),x.version=b.pmremVersion,x.blurriness=w}return x.renderTarget.texture}function g(S){let b=!1,x=_(S);x===null?T(o,l):x&&x.isColor&&(T(x,1),b=!0);let w=i.xr.getEnvironmentBlendMode();w==="additive"?t.buffers.color.setClear(0,0,0,1,r):w==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(i.autoClear||b)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function y(S,b){let x=_(b);x&&x.isCubeTexture?(c===void 0&&(c=new tt(new Jr(1,1,1),new Yn({name:"BackgroundCubeMaterial",uniforms:cr(Gi.backgroundCube.uniforms),vertexShader:Gi.backgroundCube.vertexShader,fragmentShader:Gi.backgroundCube.fragmentShader,side:pn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),c.geometry.deleteAttribute("uv"),c.onBeforeRender=function(w,L,C){this.matrixWorld.copyPosition(C.matrixWorld)},Object.defineProperty(c.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(c)),c.material.uniforms.envMap.value=x,c.material.uniforms.backgroundBlurriness.value=b.backgroundBlurriness,c.material.uniforms.backgroundIntensity.value=b.backgroundIntensity,c.material.uniforms.backgroundRotation.value.setFromMatrix4(gM.makeRotationFromEuler(b.backgroundRotation)).transpose(),x.isRenderTargetTexture===!1&&c.material.uniforms.backgroundRotation.value.premultiply(Xg),c.material.toneMapped=ct.getTransfer(x.colorSpace)!==At,(h!==x||u!==x.version||d!==i.toneMapping)&&(c.material.needsUpdate=!0,h=x,u=x.version,d=i.toneMapping),c.layers.enableAll(),S.unshift(c,c.geometry,c.material,0,0,null)):x&&x.isTexture&&(a===void 0&&(a=new tt(new On(2,2),new Yn({name:"BackgroundMaterial",uniforms:cr(Gi.background.uniforms),vertexShader:Gi.background.vertexShader,fragmentShader:Gi.background.fragmentShader,side:kn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),a.geometry.deleteAttribute("normal"),Object.defineProperty(a.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(a)),a.material.uniforms.t2D.value=x,a.material.uniforms.backgroundIntensity.value=b.backgroundIntensity,a.material.toneMapped=ct.getTransfer(x.colorSpace)!==At,x.matrixAutoUpdate===!0&&x.updateMatrix(),a.material.uniforms.uvTransform.value.copy(x.matrix),(h!==x||u!==x.version||d!==i.toneMapping)&&(a.material.needsUpdate=!0,h=x,u=x.version,d=i.toneMapping),a.layers.enableAll(),S.unshift(a,a.geometry,a.material,0,0,null))}function T(S,b){S.getRGB(fh,wd(i)),t.buffers.color.setClear(fh.r,fh.g,fh.b,b,r)}function M(){c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),a!==void 0&&(a.geometry.dispose(),a.material.dispose(),a=void 0),f=new WeakMap,p!==null&&(p.dispose(),p=null)}return{getClearColor:function(){return o},setClearColor:function(S,b=1){o.set(S),l=b,T(o,l)},getClearAlpha:function(){return l},setClearAlpha:function(S){l=S,T(o,l)},render:g,addToRenderList:y,dispose:M}}function vM(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},s=d(null),r=s,o=!1;function l(U,I,D,k,B){let K=!1,G=u(U,k,D,I);r!==G&&(r=G,c(r.object)),K=f(U,k,D,B),K&&p(U,k,D,B),B!==null&&e.update(B,i.ELEMENT_ARRAY_BUFFER),(K||o)&&(o=!1,M(U,I,D,k),B!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(B).buffer))}function a(){return i.createVertexArray()}function c(U){return i.bindVertexArray(U)}function h(U){return i.deleteVertexArray(U)}function u(U,I,D,k){let B=k.wireframe===!0,K=n[I.id];K===void 0&&(K={},n[I.id]=K);let G=U.isInstancedMesh===!0?U.id:0,Q=K[G];Q===void 0&&(Q={},K[G]=Q);let X=Q[D.id];X===void 0&&(X={},Q[D.id]=X);let ee=X[B];return ee===void 0&&(ee=d(a()),X[B]=ee),ee}function d(U){let I=[],D=[],k=[];for(let B=0;B<t;B++)I[B]=0,D[B]=0,k[B]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:I,enabledAttributes:D,attributeDivisors:k,object:U,attributes:{},index:null}}function f(U,I,D,k){let B=r.attributes,K=I.attributes,G=0,Q=D.getAttributes();for(let X in Q)if(Q[X].location>=0){let de=B[X],Te=K[X];if(Te===void 0&&(X==="instanceMatrix"&&U.instanceMatrix&&(Te=U.instanceMatrix),X==="instanceColor"&&U.instanceColor&&(Te=U.instanceColor)),de===void 0||de.attribute!==Te||Te&&de.data!==Te.data)return!0;G++}return r.attributesNum!==G||r.index!==k}function p(U,I,D,k){let B={},K=I.attributes,G=0,Q=D.getAttributes();for(let X in Q)if(Q[X].location>=0){let de=K[X];de===void 0&&(X==="instanceMatrix"&&U.instanceMatrix&&(de=U.instanceMatrix),X==="instanceColor"&&U.instanceColor&&(de=U.instanceColor));let Te={};Te.attribute=de,de&&de.data&&(Te.data=de.data),B[X]=Te,G++}r.attributes=B,r.attributesNum=G,r.index=k}function _(){let U=r.newAttributes;for(let I=0,D=U.length;I<D;I++)U[I]=0}function m(U){g(U,0)}function g(U,I){let D=r.newAttributes,k=r.enabledAttributes,B=r.attributeDivisors;D[U]=1,k[U]===0&&(i.enableVertexAttribArray(U),k[U]=1),B[U]!==I&&(i.vertexAttribDivisor(U,I),B[U]=I)}function y(){let U=r.newAttributes,I=r.enabledAttributes;for(let D=0,k=I.length;D<k;D++)I[D]!==U[D]&&(i.disableVertexAttribArray(D),I[D]=0)}function T(U,I,D,k,B,K,G){G===!0?i.vertexAttribIPointer(U,I,D,B,K):i.vertexAttribPointer(U,I,D,k,B,K)}function M(U,I,D,k){_();let B=k.attributes,K=D.getAttributes(),G=I.defaultAttributeValues;for(let Q in K){let X=K[Q];if(X.location>=0){let ee=B[Q];if(ee===void 0&&(Q==="instanceMatrix"&&U.instanceMatrix&&(ee=U.instanceMatrix),Q==="instanceColor"&&U.instanceColor&&(ee=U.instanceColor)),ee!==void 0){let de=ee.normalized,Te=ee.itemSize,je=e.get(ee);if(je===void 0)continue;let $=je.buffer,ve=je.type,Ae=je.bytesPerElement,Fe=ve===i.INT||ve===i.UNSIGNED_INT||ee.gpuType===Rc;if(ee.isInterleavedBufferAttribute){let _e=ee.data,ke=_e.isInterleavedBuffer===!0?_e.stride:_e.itemSize,Bt=ee.offset;if(_e.isInstancedInterleavedBuffer||_e.isInstancedBufferAttribute){for(let Be=0;Be<X.locationSize;Be++)g(X.location+Be,_e.meshPerAttribute);U.isInstancedMesh!==!0&&k._maxInstanceCount===void 0&&(k._maxInstanceCount=_e.meshPerAttribute*_e.count)}else for(let Be=0;Be<X.locationSize;Be++)m(X.location+Be);i.bindBuffer(i.ARRAY_BUFFER,$);for(let Be=0;Be<X.locationSize;Be++)T(X.location+Be,Te/X.locationSize,ve,de,ke*Ae,(Bt+Te/X.locationSize*Be)*Ae,Fe)}else{if(ee.isInstancedBufferAttribute){for(let _e=0;_e<X.locationSize;_e++)g(X.location+_e,ee.meshPerAttribute);U.isInstancedMesh!==!0&&k._maxInstanceCount===void 0&&(k._maxInstanceCount=ee.meshPerAttribute*ee.count)}else for(let _e=0;_e<X.locationSize;_e++)m(X.location+_e);i.bindBuffer(i.ARRAY_BUFFER,$);for(let _e=0;_e<X.locationSize;_e++)T(X.location+_e,Te/X.locationSize,ve,de,Te*Ae,Te/X.locationSize*_e*Ae,Fe)}}else if(G!==void 0){let de=G[Q];if(de!==void 0)switch(de.length){case 2:i.vertexAttrib2fv(X.location,de);break;case 3:i.vertexAttrib3fv(X.location,de);break;case 4:i.vertexAttrib4fv(X.location,de);break;default:i.vertexAttrib1fv(X.location,de)}}}}y()}function S(){L();for(let U in n){let I=n[U];for(let D in I){let k=I[D];for(let B in k){let K=k[B];for(let G in K)h(K[G].object),delete K[G];delete k[B]}}delete n[U]}}function b(U){if(n[U.id]===void 0)return;let I=n[U.id];for(let D in I){let k=I[D];for(let B in k){let K=k[B];for(let G in K)h(K[G].object),delete K[G];delete k[B]}}delete n[U.id]}function x(U){for(let I in n){let D=n[I];for(let k in D){let B=D[k];if(B[U.id]===void 0)continue;let K=B[U.id];for(let G in K)h(K[G].object),delete K[G];delete B[U.id]}}}function w(U){for(let I in n){let D=n[I],k=U.isInstancedMesh===!0?U.id:0,B=D[k];if(B!==void 0){for(let K in B){let G=B[K];for(let Q in G)h(G[Q].object),delete G[Q];delete B[K]}delete D[k],Object.keys(D).length===0&&delete n[I]}}}function L(){C(),o=!0,r!==s&&(r=s,c(r.object))}function C(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:l,reset:L,resetDefaultState:C,dispose:S,releaseStatesOfGeometry:b,releaseStatesOfObject:w,releaseStatesOfProgram:x,initAttributes:_,enableAttribute:m,disableUnusedAttributes:y}}function _M(i,e,t){let n;function s(a){n=a}function r(a,c){i.drawArrays(n,a,c),t.update(c,n,1)}function o(a,c,h){h!==0&&(i.drawArraysInstanced(n,a,c,h),t.update(c,n,h))}function l(a,c,h){if(h===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,a,0,c,0,h);let d=0;for(let f=0;f<h;f++)d+=c[f];t.update(d,n,1)}this.setMode=s,this.render=r,this.renderInstances=o,this.renderMultiDraw=l}function yM(i,e,t,n){let s;function r(){if(s!==void 0)return s;if(e.has("EXT_texture_filter_anisotropic")===!0){let x=e.get("EXT_texture_filter_anisotropic");s=i.getParameter(x.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function o(x){return!(x!==ti&&n.convert(x)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function l(x){let w=x===Kn&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(x!==Bn&&x!==mn&&!w&&n.convert(x)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function a(x){if(x==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";x="mediump"}return x==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let c=t.precision!==void 0?t.precision:"highp",h=a(c);h!==c&&(Ne("WebGLRenderer:",c,"not supported, using",h,"instead."),c=h);let u=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),d=t.logarithmicDepthBuffer===!0&&u===!1;t.reversedDepthBuffer===!0&&u===!1&&Ne("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&u===!0&&Ne("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let f=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),p=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),_=i.getParameter(i.MAX_TEXTURE_SIZE),m=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),g=i.getParameter(i.MAX_VERTEX_ATTRIBS),y=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),T=i.getParameter(i.MAX_VARYING_VECTORS),M=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),S=i.getParameter(i.MAX_SAMPLES),b=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:a,textureFormatReadable:o,textureTypeReadable:l,precision:c,logarithmicDepthBuffer:d,reversedDepthBuffer:u,maxTextures:f,maxVertexTextures:p,maxTextureSize:_,maxCubemapSize:m,maxAttributes:g,maxVertexUniforms:y,maxVaryings:T,maxFragmentUniforms:M,maxSamples:S,samples:b}}function MM(i){let e=this,t=null,n=0,s=!1,r=!1,o=new Xn,l=new Je,a={value:null,needsUpdate:!1};this.uniform=a,this.numPlanes=0,this.numIntersection=0,this.init=function(u,d){let f=u.length!==0||d||n!==0||s;return s=d,n=u.length,f},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(u,d){t=h(u,d,0)},this.setState=function(u,d,f){let p=u.clippingPlanes,_=u.clipIntersection,m=u.clipShadows,g=i.get(u);if(!s||p===null||p.length===0||r&&!m)r?h(null):c();else{let y=r?0:n,T=y*4,M=g.clippingState||null;a.value=M,M=h(p,d,T,f);for(let S=0;S!==T;++S)M[S]=t[S];g.clippingState=M,this.numIntersection=_?this.numPlanes:0,this.numPlanes+=y}};function c(){a.value!==t&&(a.value=t,a.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function h(u,d,f,p){let _=u!==null?u.length:0,m=null;if(_!==0){if(m=a.value,p!==!0||m===null){let g=f+_*4,y=d.matrixWorldInverse;l.getNormalMatrix(y),(m===null||m.length<g)&&(m=new Float32Array(g));for(let T=0,M=f;T!==_;++T,M+=4)o.copy(u[T]).applyMatrix4(y,l),o.normal.toArray(m,M),m[M+3]=o.constant}a.value=m,a.needsUpdate=!0}return e.numPlanes=_,e.numIntersection=0,m}}var Eg=256,bM=3,SM=20,qg=256,Yg=16,wM=3,TM=new N,EM=new Oe,xh=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new mh(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,s=100,r={}){let{size:o=256,position:l=TM}=r,a=this._renderer;this._setSize(o);let c=this._allocateTarget(),h=this._getSourceTarget(!0);t>0&&(h.texture.mipmapsAutoUpdate=!1);let u=a.autoClear,d=a.autoClearColor,f=a.autoClearDepth,p=a.autoClearStencil,_=e.background;a.autoClear=!0,a.autoClearColor=!0,a.autoClearDepth=!0,a.autoClearStencil=!0,_===null&&(e.background=a.getClearColor(EM));let m=new ro(n,s,h);return m.position.copy(l),m.update(a,e),a.autoClear=u,a.autoClearColor=d,a.autoClearDepth=f,a.autoClearStencil=p,e.background=_,t>0&&(h.texture.mipmapsAutoUpdate=!0,this._blur(c,t)),this._applyPMREM(c),c}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(Eg,Wa(e))}_fromTexture(e,t){e.mapping===as||e.mapping===Ts?this._setSize(e.image.length===0?Eg:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=gh(e,!1,!1),n=Math.log2(e)-bM;for(let s=0;s<=n;s++)t.texture.mipmaps.push({width:e>>s,height:e>>s});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=gh(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=AM(),this._integrationMaterial=RM());let t=this._cubeSize,n=e.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/Yg);for(let o=0;o<=n;o++){let l=i.lodToRoughness(o,n);if(o>n-wM)r.roughness.value=l,this._cubeMapGenerator.render(e,o,this._integrationMaterial);else{let a=l>0?Math.log2(t)+.5*Math.log2(6/(qg*Math.pow(l,4)))+.5:0;s.roughness.value=l,s.lodBias.value=a,this._cubeMapGenerator.render(e,o,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=CM());let n=this._blurMaterial,s=n.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(e,0,n),s.envMap.value=e.texture,this._cubeMapGenerator.render(r,0,n)}};function AM(){return mo("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${qg}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function RM(){return mo("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:Yg}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function CM(){return mo("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${SM}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function IM(i){let e=new WeakMap,t=new WeakMap,n=null;function s(d,f=!1){return d==null?null:f?o(d):r(d)}function r(d){if(d&&d.isTexture){let f=d.mapping;if(f===Da||f===Ua)if(e.has(d)){let p=e.get(d).texture;return l(p,d.mapping)}else{let p=d.image;if(p&&p.height>0){let _=new Ya(p.height);return _.fromEquirectangularTexture(i,d),e.set(d,_),d.addEventListener("dispose",c),l(_.texture,d.mapping)}else return null}}return d}function o(d){if(d&&d.isTexture&&d.isPMREMTexture!==!0){let f=d.mapping,p=f===Da||f===Ua,_=f===as||f===Ts;if(p||_){let m=t.get(d),g=m!==void 0?m.texture.pmremVersion:0;if(d.isRenderTargetTexture&&d.pmremVersion!==g)return n===null&&(n=new xh(i)),m=p?n.fromEquirectangular(d,m):n.fromCubemap(d,m),m.texture.pmremVersion=d.pmremVersion,t.set(d,m),m.texture;if(m!==void 0)return m.texture;{let y=d.image;return p&&y&&y.height>0||_&&y&&a(y)?(n===null&&(n=new xh(i)),m=p?n.fromEquirectangular(d):n.fromCubemap(d),m.texture.pmremVersion=d.pmremVersion,t.set(d,m),d.addEventListener("dispose",h),m.texture):null}}}return d}function l(d,f){return f===Da?d.mapping=as:f===Ua&&(d.mapping=Ts),d}function a(d){let f=0,p=6;for(let _=0;_<p;_++)d[_]!==void 0&&f++;return f===p}function c(d){let f=d.target;f.removeEventListener("dispose",c);let p=e.get(f);p!==void 0&&(e.delete(f),p.dispose())}function h(d){let f=d.target;f.removeEventListener("dispose",h);let p=t.get(f);p!==void 0&&(t.delete(f),p.dispose())}function u(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:s,dispose:u}}function PM(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let s=i.getExtension(n);return e[n]=s,s}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let s=t(n);return s===null&&ei("WebGLRenderer: "+n+" extension not supported."),s}}}function LM(i,e,t,n){let s={},r=new WeakMap,o=new FinalizationRegistry(p=>delete s[p]);function l(p){a(p.target)}function a(p){p.index!==null&&e.remove(p.index);for(let m in p.attributes)e.remove(p.attributes[m]);p.removeEventListener("dispose",l),delete s[p.id],o.unregister(p);let _=r.get(p);_&&(e.remove(_),r.delete(p)),n.releaseStatesOfGeometry(p),p.isInstancedBufferGeometry===!0&&delete p._maxInstanceCount,t.memory.geometries--}function c(p,_){return s[_.id]!==void 0||(_.addEventListener("dispose",l),s[_.id]=new WeakRef(_),o.register(_,_.id,_),t.memory.geometries++),_}function h(p){let _=p.attributes;for(let m in _)e.update(_[m],i.ARRAY_BUFFER)}function u(p){let _=p.index,m=p.attributes.position,g=0;if(m===void 0)return;let y=_!==null?_.count:m.count-1,T=m.count>=65535?$s:Ks,M=new T(Math.ceil(y/3)*6,1),S=M.array;if(_!==null){let x=_.array;g=_.version;for(let w=0,L=0;w<y;w+=3){let C=x[w+0],U=x[w+1],I=x[w+2];S[L++]=C,S[L++]=U,S[L++]=U,S[L++]=I,S[L++]=I,S[L++]=C}}else{g=m.version;for(let x=0,w=0;x<y;x+=3){let L=x+0,C=x+1,U=x+2;S[w++]=L,S[w++]=C,S[w++]=C,S[w++]=U,S[w++]=U,S[w++]=L}}M.version=g;let b=r.get(p);b&&e.remove(b),r.set(p,M)}function d(p){let _=r.get(p);if(_){let m=p.index;m!==null&&_.version<m.version&&u(p)}else u(p);return r.get(p)}function f(){for(let p in s){let _=s[p].deref();_!==void 0&&a(_)}}return{get:c,update:h,getWireframeAttribute:d,dispose:f}}function NM(i,e,t){let n;function s(u){n=u}let r,o;function l(u){r=u.type,o=u.bytesPerElement}function a(u,d){i.drawElements(n,d,r,u*o),t.update(d,n,1)}function c(u,d,f){f!==0&&(i.drawElementsInstanced(n,d,r,u*o,f),t.update(d,n,f))}function h(u,d,f){if(f===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,d,0,r,u,0,f);let _=0;for(let m=0;m<f;m++)_+=d[m];t.update(_,n,1)}this.setMode=s,this.setIndex=l,this.render=a,this.renderInstances=c,this.renderMultiDraw=h}function DM(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,o,l){switch(t.calls++,o){case i.TRIANGLES:t.triangles+=l*(r/3);break;case i.LINES:t.lines+=l*(r/2);break;case i.LINE_STRIP:t.lines+=l*(r-1);break;case i.LINE_LOOP:t.lines+=l*r;break;case i.POINTS:t.points+=l*r;break;default:He("WebGLInfo: Unknown draw mode:",o);break}}function s(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:s,update:n}}function UM(i,e,t){let n=new WeakMap,s=new st;function r(o,l,a){let c=o.morphTargetInfluences,h=l.morphAttributes.position||l.morphAttributes.normal||l.morphAttributes.color,u=h!==void 0?h.length:0,d=n.get(l);if(d===void 0||d.count!==u){let L=function(){x.dispose(),n.delete(l),l.removeEventListener("dispose",L)};d!==void 0&&d.texture.dispose();let f=l.morphAttributes.position!==void 0,p=l.morphAttributes.normal!==void 0,_=l.morphAttributes.color!==void 0,m=l.morphAttributes.position||[],g=l.morphAttributes.normal||[],y=l.morphAttributes.color||[],T=0;f===!0&&(T=1),p===!0&&(T=2),_===!0&&(T=3);let M=l.attributes.position.count*T,S=1;M>e.maxTextureSize&&(S=Math.ceil(M/e.maxTextureSize),M=e.maxTextureSize);let b=new Float32Array(M*S*4*u),x=new ta(b,M,S,u);x.type=mn,x.needsUpdate=!0;let w=T*4;for(let C=0;C<u;C++){let U=m[C],I=g[C],D=y[C],k=M*S*4*C;for(let B=0;B<U.count;B++){let K=B*w;f===!0&&(s.fromBufferAttribute(U,B),b[k+K+0]=s.x,b[k+K+1]=s.y,b[k+K+2]=s.z,b[k+K+3]=0),p===!0&&(s.fromBufferAttribute(I,B),b[k+K+4]=s.x,b[k+K+5]=s.y,b[k+K+6]=s.z,b[k+K+7]=0),_===!0&&(s.fromBufferAttribute(D,B),b[k+K+8]=s.x,b[k+K+9]=s.y,b[k+K+10]=s.z,b[k+K+11]=D.itemSize===4?s.w:1)}}d={count:u,texture:x,size:new ne(M,S)},n.set(l,d),l.addEventListener("dispose",L)}if(o.isInstancedMesh===!0&&o.morphTexture!==null)a.getUniforms().setValue(i,"morphTexture",o.morphTexture,t);else{let f=0;for(let _=0;_<c.length;_++)f+=c[_];let p=l.morphTargetsRelative?1:1-f;a.getUniforms().setValue(i,"morphTargetBaseInfluence",p),a.getUniforms().setValue(i,"morphTargetInfluences",c)}a.getUniforms().setValue(i,"morphTargetsTexture",d.texture,t),a.getUniforms().setValue(i,"morphTargetsTextureSize",d.size)}return{update:r}}function OM(i,e,t,n,s){let r=new WeakMap;function o(c){let h=s.render.frame,u=c.geometry,d=e.get(c,u);if(r.get(d)!==h&&(e.update(d),r.set(d,h)),c.isInstancedMesh&&(c.hasEventListener("dispose",a)===!1&&c.addEventListener("dispose",a),r.get(c)!==h&&(t.update(c.instanceMatrix,i.ARRAY_BUFFER),c.instanceColor!==null&&t.update(c.instanceColor,i.ARRAY_BUFFER),r.set(c,h))),c.isSkinnedMesh){let f=c.skeleton;r.get(f)!==h&&(f.update(),r.set(f,h))}return d}function l(){r=new WeakMap}function a(c){let h=c.target;h.removeEventListener("dispose",a),n.releaseStatesOfObject(h),t.remove(h.instanceMatrix),h.instanceColor!==null&&t.remove(h.instanceColor)}return{update:o,dispose:l}}var FM={[ed]:"LINEAR_TONE_MAPPING",[td]:"REINHARD_TONE_MAPPING",[nd]:"CINEON_TONE_MAPPING",[id]:"ACES_FILMIC_TONE_MAPPING",[rd]:"AGX_TONE_MAPPING",[od]:"NEUTRAL_TONE_MAPPING",[sd]:"CUSTOM_TONE_MAPPING"};function kM(i,e,t,n,s,r){let o=new bn(e,t,{type:i,depthBuffer:s,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),l=null,a=null,c=null,h=new Lt;h.setAttribute("position",new Ze([-1,3,0,-1,-1,0,3,-1,0],3)),h.setAttribute("uv",new Ze([0,2,0,0,2,0],2));let u=new gc({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),d=new tt(h,u),f=new rs(-1,1,1,-1,0,1),p=null,_=null,m=!1,g,y=null,T=[],M=!1,S=performance.now();this.setSize=function(b,x){o.setSize(b,x),l!==null&&l.setSize(b,x),a!==null&&a.setSize(b,x);for(let w=0;w<T.length;w++){let L=T[w];L.setSize&&L.setSize(b,x)}},this.setEffects=function(b){T=b,M=T.length>0&&T[0].isRenderPass===!0;let x=o.width,w=o.height;T.length>0&&l===null&&(l=new bn(x,w,{type:Kn,depthBuffer:!1,stencilBuffer:!1}),a=new bn(x,w,{type:Kn,depthBuffer:!1,stencilBuffer:!1}));let L=s===!0&&T.some(C=>C.needsDepthTexture===!0);L!==(o.depthTexture!==null)&&(L===!0&&c===null&&(c=new mi(x,w),r===!0&&(c.format=zi,c.type=lr)),o.dispose(),o.depthTexture=L?c:null,o.resolveDepthBuffer=L,o.storeMultisampledDepthBuffer=L);for(let C=0;C<T.length;C++){let U=T[C];U.setSize&&U.setSize(x,w),L&&U.needsDepthTexture===!0&&U.setDepthTexture&&U.setDepthTexture(c)}},this.begin=function(b,x){if(m||b.toneMapping===ki&&T.length===0)return!1;if(y=x,x!==null){let w=x.width,L=x.height;(o.width!==w||o.height!==L)&&this.setSize(w,L)}return M===!1&&b.setRenderTarget(o),g=b.toneMapping,b.toneMapping=ki,!0},this.hasRenderPass=function(){return M},this.end=function(b){b.toneMapping=g,m=!0;let x=performance.now(),w=(x-S)/1e3;S=x;let L=o,C=l;for(let U=0;U<T.length;U++){let I=T[U];I.enabled!==!1&&(I.render(b,C,L,w),I.needsSwap!==!1&&(L=C,C=C===l?a:l))}if(p!==b.outputColorSpace||_!==b.toneMapping){p=b.outputColorSpace,_=b.toneMapping,u.defines={},ct.getTransfer(p)===At&&(u.defines.SRGB_TRANSFER="");let U=FM[_];U&&(u.defines[U]=""),u.needsUpdate=!0}u.uniforms.tDiffuse.value=L.texture,b.setRenderTarget(y),b.render(d,f),y=null,m=!1},this.isCompositing=function(){return m},this.dispose=function(){o.dispose(),l!==null&&l.dispose(),a!==null&&a.dispose(),c!==null&&c.dispose(),h.dispose(),u.dispose()}}var Kg=new on,$g=new mi(1,1),Zg=new la(1),Jg=new ta,jg=new rc,Qg=new aa,Ag=[],Rg=[],Cg=new Float32Array(16),Ig=new Float32Array(9),Pg=new Float32Array(4);function go(i,e,t){let n=i[0];if(n<=0||n>0)return i;let s=e*t,r=Ag[s];if(r===void 0&&(r=new Float32Array(s),Ag[s]=r),e!==0){n.toArray(r,0);for(let o=1,l=0;o!==e;++o)l+=t,i[o].toArray(r,l)}return r}function ln(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function cn(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function _h(i,e){let t=Rg[e];t===void 0&&(t=new Int32Array(e),Rg[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function BM(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function zM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(ln(t,e))return;i.uniform2fv(this.addr,e),cn(t,e)}}function HM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(ln(t,e))return;i.uniform3fv(this.addr,e),cn(t,e)}}function GM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(ln(t,e))return;i.uniform4fv(this.addr,e),cn(t,e)}}function VM(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(ln(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),cn(t,e)}else{if(ln(t,n))return;Pg.set(n),i.uniformMatrix2fv(this.addr,!1,Pg),cn(t,n)}}function WM(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(ln(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),cn(t,e)}else{if(ln(t,n))return;Ig.set(n),i.uniformMatrix3fv(this.addr,!1,Ig),cn(t,n)}}function XM(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(ln(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),cn(t,e)}else{if(ln(t,n))return;Cg.set(n),i.uniformMatrix4fv(this.addr,!1,Cg),cn(t,n)}}function qM(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function YM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(ln(t,e))return;i.uniform2iv(this.addr,e),cn(t,e)}}function KM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(ln(t,e))return;i.uniform3iv(this.addr,e),cn(t,e)}}function $M(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(ln(t,e))return;i.uniform4iv(this.addr,e),cn(t,e)}}function ZM(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function JM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(ln(t,e))return;i.uniform2uiv(this.addr,e),cn(t,e)}}function jM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(ln(t,e))return;i.uniform3uiv(this.addr,e),cn(t,e)}}function QM(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(ln(t,e))return;i.uniform4uiv(this.addr,e),cn(t,e)}}function yh(i){return i.version===0&&(i.compareFunction=xd,i.needsUpdate=!0),i}function eb(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_2D_SHADOW?r=yh($g):r=Kg,t.setTexture2D(e||r,s)}function tb(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture3D(e||jg,s)}function nb(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=yh(Zg):r=Qg,t.setTextureCube(e||r,s)}function ib(i,e,t){let n=this.cache,s=t.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),t.setTexture2DArray(e||Jg,s)}function sb(i){switch(i){case 5126:return BM;case 35664:return zM;case 35665:return HM;case 35666:return GM;case 35674:return VM;case 35675:return WM;case 35676:return XM;case 5124:case 35670:return qM;case 35667:case 35671:return YM;case 35668:case 35672:return KM;case 35669:case 35673:return $M;case 5125:return ZM;case 36294:return JM;case 36295:return jM;case 36296:return QM;case 35678:case 36198:case 36298:case 36306:case 35682:return eb;case 35679:case 36299:case 36307:return tb;case 35680:case 36300:case 36308:case 36293:return nb;case 36289:case 36303:case 36311:case 36292:return ib}}function rb(i,e){i.uniform1fv(this.addr,e)}function ob(i,e){let t=go(e,this.size,2);i.uniform2fv(this.addr,t)}function ab(i,e){let t=go(e,this.size,3);i.uniform3fv(this.addr,t)}function lb(i,e){let t=go(e,this.size,4);i.uniform4fv(this.addr,t)}function cb(i,e){let t=go(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function hb(i,e){let t=go(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function ub(i,e){let t=go(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function db(i,e){i.uniform1iv(this.addr,e)}function fb(i,e){i.uniform2iv(this.addr,e)}function pb(i,e){i.uniform3iv(this.addr,e)}function mb(i,e){i.uniform4iv(this.addr,e)}function gb(i,e){i.uniform1uiv(this.addr,e)}function xb(i,e){i.uniform2uiv(this.addr,e)}function vb(i,e){i.uniform3uiv(this.addr,e)}function _b(i,e){i.uniform4uiv(this.addr,e)}function yb(i,e,t){let n=this.cache,s=e.length,r=_h(t,s);ln(n,r)||(i.uniform1iv(this.addr,r),cn(n,r));let o;this.type===i.SAMPLER_2D_SHADOW?o=yh($g):o=Kg;for(let l=0;l!==s;++l)t.setTexture2D(e[l]||o,r[l])}function Mb(i,e,t){let n=this.cache,s=e.length,r=_h(t,s);ln(n,r)||(i.uniform1iv(this.addr,r),cn(n,r));for(let o=0;o!==s;++o)t.setTexture3D(e[o]||jg,r[o])}function bb(i,e,t){let n=this.cache,s=e.length,r=_h(t,s);ln(n,r)||(i.uniform1iv(this.addr,r),cn(n,r));let o;this.type===i.SAMPLER_CUBE_SHADOW?o=yh(Zg):o=Qg;for(let l=0;l!==s;++l)t.setTextureCube(e[l]||o,r[l])}function Sb(i,e,t){let n=this.cache,s=e.length,r=_h(t,s);ln(n,r)||(i.uniform1iv(this.addr,r),cn(n,r));for(let o=0;o!==s;++o)t.setTexture2DArray(e[o]||Jg,r[o])}function wb(i){switch(i){case 5126:return rb;case 35664:return ob;case 35665:return ab;case 35666:return lb;case 35674:return cb;case 35675:return hb;case 35676:return ub;case 5124:case 35670:return db;case 35667:case 35671:return fb;case 35668:case 35672:return pb;case 35669:case 35673:return mb;case 5125:return gb;case 36294:return xb;case 36295:return vb;case 36296:return _b;case 35678:case 36198:case 36298:case 36306:case 35682:return yb;case 35679:case 36299:case 36307:return Mb;case 35680:case 36300:case 36308:case 36293:return bb;case 36289:case 36303:case 36311:case 36292:return Sb}}var Pd=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=sb(t.type)}},Ld=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=wb(t.type)}},Nd=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let s=this.seq;for(let r=0,o=s.length;r!==o;++r){let l=s[r];l.setValue(e,t[l.id],n)}}},Rd=/(\w+)(\])?(\[|\.)?/g;function Lg(i,e){i.seq.push(e),i.map[e.id]=e}function Tb(i,e,t){let n=i.name,s=n.length;for(Rd.lastIndex=0;;){let r=Rd.exec(n),o=Rd.lastIndex,l=r[1],a=r[2]==="]",c=r[3];if(a&&(l=l|0),c===void 0||c==="["&&o+2===s){Lg(t,c===void 0?new Pd(l,i,e):new Ld(l,i,e));break}else{let u=t.map[l];u===void 0&&(u=new Nd(l),Lg(t,u)),t=u}}}var po=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let o=0;o<n;++o){let l=e.getActiveUniform(t,o),a=e.getUniformLocation(t,l.name);Tb(l,a,this)}let s=[],r=[];for(let o of this.seq)o.type===e.SAMPLER_2D_SHADOW||o.type===e.SAMPLER_CUBE_SHADOW||o.type===e.SAMPLER_2D_ARRAY_SHADOW?s.push(o):r.push(o);s.length>0&&(this.seq=s.concat(r))}setValue(e,t,n,s){let r=this.map[t];r!==void 0&&r.setValue(e,n,s)}setOptional(e,t,n){let s=t[n];s!==void 0&&this.setValue(e,n,s)}static upload(e,t,n,s){for(let r=0,o=t.length;r!==o;++r){let l=t[r],a=n[l.id];a.needsUpdate!==!1&&l.setValue(e,a.value,s)}}static seqWithValue(e,t){let n=[];for(let s=0,r=e.length;s!==r;++s){let o=e[s];o.id in t&&n.push(o)}return n}};function Ng(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}var Eb=37297,Ab=0;function Rb(i,e){let t=i.split(`
`),n=[],s=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let o=s;o<r;o++){let l=o+1;n.push(`${l===e?">":" "} ${l}: ${t[o]}`)}return n.join(`
`)}var Dg=new Je;function Cb(i){ct._getMatrix(Dg,ct.workingColorSpace,i);let e=`mat3( ${Dg.elements.map(t=>t.toFixed(4))} )`;switch(ct.getTransfer(i)){case Qo:return[e,"LinearTransferOETF"];case At:return[e,"sRGBTransferOETF"];default:return Ne("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function Ug(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),r=(i.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let o=/ERROR: 0:(\d+)/.exec(r);if(o){let l=parseInt(o[1]);return t.toUpperCase()+`

`+r+`

`+Rb(i.getShaderSource(e),l)}else return r}function Ib(i,e){let t=Cb(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var Pb={[ed]:"Linear",[td]:"Reinhard",[nd]:"Cineon",[id]:"ACESFilmic",[rd]:"AgX",[od]:"Neutral",[sd]:"Custom"};function Lb(i,e){let t=Pb[e];return t===void 0?(Ne("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var ph=new N;function Nb(){ct.getLuminanceCoefficients(ph);let i=ph.x.toFixed(4),e=ph.y.toFixed(4),t=ph.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function Db(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(qa).join(`
`)}function Ub(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function Ob(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(e,s),o=r.name,l=1;r.type===i.FLOAT_MAT2&&(l=2),r.type===i.FLOAT_MAT3&&(l=3),r.type===i.FLOAT_MAT4&&(l=4),t[o]={type:r.type,location:i.getAttribLocation(e,o),locationSize:l}}return t}function qa(i){return i!==""}function Og(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function Fg(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var Fb=/^[ \t]*#include +<([\w\d./]+)>/gm;function Dd(i){return i.replace(Fb,kb)}function kb(i,e){let t=at[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Dd(t)}var Bb=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function kg(i){return i.replace(Bb,zb)}function zb(i,e,t,n){let s="";for(let r=parseInt(e);r<parseInt(t);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Bg(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var Hb={[Ca]:"SHADOWMAP_TYPE_PCF",[oo]:"SHADOWMAP_TYPE_VSM"};function Gb(i){return Hb[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var Vb={[Ts]:"ENVMAP_MODE_REFRACTION"};function Wb(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":Vb[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var Xb={[Qu]:"ENVMAP_BLENDING_MULTIPLY",[Qm]:"ENVMAP_BLENDING_MIX",[eg]:"ENVMAP_BLENDING_ADD"};function qb(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":Xb[i.combine]||"ENVMAP_BLENDING_NONE"}function Yb(i,e,t,n){let s=i.getContext(),r=t.defines,o=t.vertexShader,l=t.fragmentShader,a=Gb(t),c=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",h=Wb(t),u=qb(t),d=Db(t),f=Ub(r),p=s.createProgram(),_,m,g=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(_=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(qa).join(`
`),_.length>0&&(_+=`
`),m=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f].filter(qa).join(`
`),m.length>0&&(m+=`
`)):(_=[Bg(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+h:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+a:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(qa).join(`
`),m=[Bg(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,f,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+c:"",t.envMap?"#define "+h:"",t.envMap?"#define "+u:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+a:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==ki?"#define TONE_MAPPING":"",t.toneMapping!==ki?at.tonemapping_pars_fragment:"",t.toneMapping!==ki?Lb("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",at.colorspace_pars_fragment,Ib("linearToOutputTexel",t.outputColorSpace),Nb(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(qa).join(`
`)),o=Dd(o),o=Og(o,t),o=Fg(o,t),l=Dd(l),l=Og(l,t),l=Fg(l,t),o=kg(o),l=kg(l),t.isRawShaderMaterial!==!0&&(g=`#version 300 es
`,_=[d,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+_,m=["#define varying in",t.glslVersion===fo?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===fo?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+m);let y=g+_+o,T=g+m+l,M=Ng(s,s.VERTEX_SHADER,y),S=Ng(s,s.FRAGMENT_SHADER,T);s.attachShader(p,M),s.attachShader(p,S),t.index0AttributeName!==void 0?s.bindAttribLocation(p,0,t.index0AttributeName):t.hasPositionAttribute===!0&&s.bindAttribLocation(p,0,"position"),s.linkProgram(p);function b(C){if(i.debug.checkShaderErrors){let U=s.getProgramInfoLog(p)||"",I=s.getShaderInfoLog(M)||"",D=s.getShaderInfoLog(S)||"",k=U.trim(),B=I.trim(),K=D.trim(),G=!0,Q=!0;if(s.getProgramParameter(p,s.LINK_STATUS)===!1)if(G=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,p,M,S);else{let X=Ug(s,M,"vertex"),ee=Ug(s,S,"fragment");He("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(p,s.VALIDATE_STATUS)+`

Material Name: `+C.name+`
Material Type: `+C.type+`

Program Info Log: `+k+`
`+X+`
`+ee)}else k!==""?Ne("WebGLProgram: Program Info Log:",k):(B===""||K==="")&&(Q=!1);Q&&(C.diagnostics={runnable:G,programLog:k,vertexShader:{log:B,prefix:_},fragmentShader:{log:K,prefix:m}})}s.deleteShader(M),s.deleteShader(S),x=new po(s,p),w=Ob(s,p)}let x;this.getUniforms=function(){return x===void 0&&b(this),x};let w;this.getAttributes=function(){return w===void 0&&b(this),w};let L=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return L===!1&&(L=s.getProgramParameter(p,Eb)),L},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(p),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=Ab++,this.cacheKey=e,this.usedTimes=1,this.program=p,this.vertexShader=M,this.fragmentShader=S,this}var Kb=0,Ud=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let s=this._getShaderCacheForMaterial(e);return s.has(t)===!1&&(s.add(t),t.usedTimes++),s.has(n)===!1&&(s.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new Od(e),t.set(e,n)),n}},Od=class{constructor(e){this.id=Kb++,this.code=e,this.usedTimes=0}};function $b(i){return i===Es||i===Ha||i===Ga}function Zb(i,e,t,n,s,r){let o=new Vr,l=new Ud,a=new Set,c=[],h=new Map,u=n.logarithmicDepthBuffer,d={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function f(x){return a.add(x),x===0?"uv":`uv${x}`}function p(x,w,L,C,U,I){let D=C.fog,k=U.geometry,B=x.isMeshStandardMaterial||x.isMeshLambertMaterial||x.isMeshPhongMaterial?C.environment:null,K=x.isMeshStandardMaterial||x.isMeshLambertMaterial&&!x.envMap||x.isMeshPhongMaterial&&!x.envMap,G=e.get(x.envMap||B,K),Q=d[x.type],X=n.precision;x.precision!==null&&(X=n.getMaxPrecision(x.precision),X!==x.precision&&Ne("WebGLProgram.getParameters:",x.precision,"not supported, using",X,"instead."));let ee=k.morphAttributes.position||k.morphAttributes.normal||k.morphAttributes.color,de=ee!==void 0?ee.length:0,Te=0;k.morphAttributes.position!==void 0&&(Te=1),k.morphAttributes.normal!==void 0&&(Te=2),k.morphAttributes.color!==void 0&&(Te=3);let je,$,ve,Ae;if(Q){let Me=Gi[Q];je=Me.vertexShader,$=Me.fragmentShader}else{je=x.vertexShader,$=x.fragmentShader;let Me=l.getVertexShaderStage(x),ot=l.getFragmentShaderStage(x);l.update(x,Me,ot),ve=Me.id,Ae=ot.id}let Fe=i.getRenderTarget(),_e=i.state.buffers.depth.getReversed(),ke=U.isInstancedMesh===!0,Bt=U.isBatchedMesh===!0,Be=!!x.map,lt=!!x.matcap,vt=!!G,te=vt&&G.isPMREMTexture===!0,he=!!x.aoMap,ae=!!x.lightMap,Ee=!!x.bumpMap&&x.wireframe===!1,ge=!!x.normalMap,et=!!x.displacementMap,De=!!x.emissiveMap,ut=!!x.metalnessMap,gt=!!x.roughnessMap,St=x.anisotropy>0,F=x.clearcoat>0,Jt=x.diffuseRoughness>0,dt=x.dispersion>0,Nt=x.retroreflectivity>0,le=x.iridescence>0,Xt=x.sheen>0,ze=x.transmission>0,$e=St&&!!x.anisotropyMap,R=F&&!!x.clearcoatMap,E=F&&!!x.clearcoatNormalMap,z=F&&!!x.clearcoatRoughnessMap,ie=Jt&&!!x.diffuseRoughnessMap,j=le&&!!x.iridescenceMap,ce=le&&!!x.iridescenceThicknessMap,fe=Xt&&!!x.sheenColorMap,Z=Xt&&!!x.sheenRoughnessMap,J=!!x.specularMap,ue=!!x.specularColorMap,Re=!!x.specularIntensityMap,P=ze&&!!x.transmissionMap,Y=ze&&!!x.thicknessMap,se=!!x.gradientMap,oe=!!x.alphaMap,xe=x.alphaTest>0,ye=!!x.alphaHash,Ve=!!x.extensions,re=ki;x.toneMapped&&(Fe===null||Fe.isXRRenderTarget===!0)&&(re=i.toneMapping);let nt=te?G.isCompressedCubeTexture?G.image[0].mipmaps:G.mipmaps:null,Le={shaderID:Q,shaderType:x.type,shaderName:x.name,vertexShader:je,fragmentShader:$,defines:x.defines,customVertexShaderID:ve,customFragmentShaderID:Ae,isRawShaderMaterial:x.isRawShaderMaterial===!0,glslVersion:x.glslVersion,precision:X,batching:Bt,batchingColor:Bt&&U._colorsTexture!==null,instancing:ke,instancingColor:ke&&U.instanceColor!==null,instancingMorph:ke&&U.morphTexture!==null,outputColorSpace:Fe===null?i.outputColorSpace:Fe.isXRRenderTarget===!0?Fe.texture.colorSpace:ct.workingColorSpace,alphaToCoverage:!!x.alphaToCoverage,map:Be,matcap:lt,envMap:vt,envMapMode:vt&&G.mapping,envMapPMREM:te,envMapMaxLod:te?nt.length-1:null,envMapSize:te?nt[0].width:null,aoMap:he,lightMap:ae,bumpMap:Ee,normalMap:ge,displacementMap:et,emissiveMap:De,normalMapObjectSpace:ge&&x.normalMapType===sg,normalMapTangentSpace:ge&&x.normalMapType===hh,packedNormalMap:ge&&x.normalMapType===hh&&$b(x.normalMap.format),metalnessMap:ut,roughnessMap:gt,anisotropy:St,anisotropyMap:$e,clearcoat:F,clearcoatMap:R,clearcoatNormalMap:E,clearcoatRoughnessMap:z,diffuseRoughness:Jt,diffuseRoughnessMap:ie,dispersion:dt,retroreflection:Nt,iridescence:le,iridescenceMap:j,iridescenceThicknessMap:ce,sheen:Xt,sheenColorMap:fe,sheenRoughnessMap:Z,specularMap:J,specularColorMap:ue,specularIntensityMap:Re,transmission:ze,transmissionMap:P,thicknessMap:Y,gradientMap:se,opaque:x.transparent===!1&&x.blending===ao&&x.alphaToCoverage===!1,alphaMap:oe,alphaTest:xe,alphaHash:ye,combine:x.combine,mapUv:Be&&f(x.map.channel),aoMapUv:he&&f(x.aoMap.channel),lightMapUv:ae&&f(x.lightMap.channel),bumpMapUv:Ee&&f(x.bumpMap.channel),normalMapUv:ge&&f(x.normalMap.channel),displacementMapUv:et&&f(x.displacementMap.channel),emissiveMapUv:De&&f(x.emissiveMap.channel),metalnessMapUv:ut&&f(x.metalnessMap.channel),roughnessMapUv:gt&&f(x.roughnessMap.channel),anisotropyMapUv:$e&&f(x.anisotropyMap.channel),clearcoatMapUv:R&&f(x.clearcoatMap.channel),clearcoatNormalMapUv:E&&f(x.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:z&&f(x.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ie&&f(x.diffuseRoughnessMap.channel),iridescenceMapUv:j&&f(x.iridescenceMap.channel),iridescenceThicknessMapUv:ce&&f(x.iridescenceThicknessMap.channel),sheenColorMapUv:fe&&f(x.sheenColorMap.channel),sheenRoughnessMapUv:Z&&f(x.sheenRoughnessMap.channel),specularMapUv:J&&f(x.specularMap.channel),specularColorMapUv:ue&&f(x.specularColorMap.channel),specularIntensityMapUv:Re&&f(x.specularIntensityMap.channel),transmissionMapUv:P&&f(x.transmissionMap.channel),thicknessMapUv:Y&&f(x.thicknessMap.channel),alphaMapUv:oe&&f(x.alphaMap.channel),vertexTangents:!!k.attributes.tangent&&(ge||St),vertexNormals:!!k.attributes.normal,vertexColors:x.vertexColors,vertexAlphas:x.vertexColors===!0&&!!k.attributes.color&&k.attributes.color.itemSize===4,pointsUvs:U.isPoints===!0&&!!k.attributes.uv&&(Be||oe),fog:!!D,useFog:x.fog===!0,fogExp2:!!D&&D.isFogExp2,flatShading:x.wireframe===!1&&(x.flatShading===!0||k.attributes.normal===void 0&&ge===!1&&(x.isMeshLambertMaterial||x.isMeshPhongMaterial||x.isMeshStandardMaterial||x.isMeshPhysicalMaterial)),sizeAttenuation:x.sizeAttenuation===!0,logarithmicDepthBuffer:u,reversedDepthBuffer:_e,skinning:U.isSkinnedMesh===!0,hasPositionAttribute:k.attributes.position!==void 0,morphTargets:k.morphAttributes.position!==void 0,morphNormals:k.morphAttributes.normal!==void 0,morphColors:k.morphAttributes.color!==void 0,morphTargetsCount:de,morphTextureStride:Te,numSunLights:w.sun.length,numDirLights:w.directional.length,numPointLights:w.point.length,numSpotLights:w.spot.length,numSpotLightMaps:w.spotLightMap.length,numRectAreaLights:w.rectArea.length,numHemiLights:w.hemi.length,numSunLightShadows:w.sunShadowMap.length,numDirLightShadows:w.directionalShadowMap.length,numPointLightShadows:w.pointShadowMap.length,numSpotLightShadows:w.spotShadowMap.length,numSpotLightShadowsWithMaps:w.numSpotLightShadowsWithMaps,numLightProbeGrids:I.filter(Me=>Me.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:x.dithering,shadowMapEnabled:i.shadowMap.enabled&&L.length>0,shadowMapType:i.shadowMap.type,toneMapping:re,decodeVideoTexture:Be&&x.map.isVideoTexture===!0&&ct.getTransfer(x.map.colorSpace)===At,decodeVideoTextureEmissive:De&&x.emissiveMap.isVideoTexture===!0&&ct.getTransfer(x.emissiveMap.colorSpace)===At,premultipliedAlpha:x.premultipliedAlpha,doubleSided:x.side===an,flipSided:x.side===pn,useDepthPacking:x.depthPacking>=0,depthPacking:x.depthPacking||0,index0AttributeName:x.index0AttributeName,extensionClipCullDistance:Ve&&x.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Ve&&x.extensions.multiDraw===!0||Bt)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:x.customProgramCacheKey()};return Le.vertexUv1s=a.has(1),Le.vertexUv2s=a.has(2),Le.vertexUv3s=a.has(3),a.clear(),Le}function _(x){let w=[];if(x.shaderID?w.push(x.shaderID):(w.push(x.customVertexShaderID),w.push(x.customFragmentShaderID)),x.defines!==void 0)for(let L in x.defines)w.push(L),w.push(x.defines[L]);return x.isRawShaderMaterial===!1&&(m(w,x),g(w,x)),w.push(x.customProgramCacheKey),w.join()}function m(x,w){x.push(w.precision),x.push(w.outputColorSpace),x.push(w.envMapMode),x.push(w.envMapPMREM),x.push(w.envMapMaxLod),x.push(w.envMapSize),x.push(w.mapUv),x.push(w.alphaMapUv),x.push(w.lightMapUv),x.push(w.aoMapUv),x.push(w.bumpMapUv),x.push(w.normalMapUv),x.push(w.displacementMapUv),x.push(w.emissiveMapUv),x.push(w.metalnessMapUv),x.push(w.roughnessMapUv),x.push(w.anisotropyMapUv),x.push(w.clearcoatMapUv),x.push(w.clearcoatNormalMapUv),x.push(w.clearcoatRoughnessMapUv),x.push(w.diffuseRoughnessMapUv),x.push(w.iridescenceMapUv),x.push(w.iridescenceThicknessMapUv),x.push(w.sheenColorMapUv),x.push(w.sheenRoughnessMapUv),x.push(w.specularMapUv),x.push(w.specularColorMapUv),x.push(w.specularIntensityMapUv),x.push(w.transmissionMapUv),x.push(w.thicknessMapUv),x.push(w.combine),x.push(w.fogExp2),x.push(w.sizeAttenuation),x.push(w.morphTargetsCount),x.push(w.numSunLights),x.push(w.numDirLights),x.push(w.numPointLights),x.push(w.numSpotLights),x.push(w.numSpotLightMaps),x.push(w.numHemiLights),x.push(w.numRectAreaLights),x.push(w.numSunLightShadows),x.push(w.numDirLightShadows),x.push(w.numPointLightShadows),x.push(w.numSpotLightShadows),x.push(w.numSpotLightShadowsWithMaps),x.push(w.numLightProbeGrids),x.push(w.shadowMapType),x.push(w.toneMapping),x.push(w.numClippingPlanes),x.push(w.numClipIntersection),x.push(w.depthPacking)}function g(x,w){o.disableAll(),w.instancing&&o.enable(0),w.instancingColor&&o.enable(1),w.instancingMorph&&o.enable(2),w.matcap&&o.enable(3),w.envMap&&o.enable(4),w.normalMapObjectSpace&&o.enable(5),w.normalMapTangentSpace&&o.enable(6),w.clearcoat&&o.enable(7),w.iridescence&&o.enable(8),w.alphaTest&&o.enable(9),w.vertexColors&&o.enable(10),w.vertexAlphas&&o.enable(11),w.vertexUv1s&&o.enable(12),w.vertexUv2s&&o.enable(13),w.vertexUv3s&&o.enable(14),w.vertexTangents&&o.enable(15),w.anisotropy&&o.enable(16),w.alphaHash&&o.enable(17),w.batching&&o.enable(18),w.dispersion&&o.enable(19),w.retroreflection&&o.enable(24),w.diffuseRoughness&&o.enable(25),w.batchingColor&&o.enable(20),w.gradientMap&&o.enable(21),w.packedNormalMap&&o.enable(22),w.vertexNormals&&o.enable(23),x.push(o.mask),o.disableAll(),w.fog&&o.enable(0),w.useFog&&o.enable(1),w.flatShading&&o.enable(2),w.logarithmicDepthBuffer&&o.enable(3),w.reversedDepthBuffer&&o.enable(4),w.skinning&&o.enable(5),w.morphTargets&&o.enable(6),w.morphNormals&&o.enable(7),w.morphColors&&o.enable(8),w.premultipliedAlpha&&o.enable(9),w.shadowMapEnabled&&o.enable(10),w.doubleSided&&o.enable(11),w.flipSided&&o.enable(12),w.useDepthPacking&&o.enable(13),w.dithering&&o.enable(14),w.transmission&&o.enable(15),w.sheen&&o.enable(16),w.opaque&&o.enable(17),w.pointsUvs&&o.enable(18),w.decodeVideoTexture&&o.enable(19),w.decodeVideoTextureEmissive&&o.enable(20),w.alphaToCoverage&&o.enable(21),w.numLightProbeGrids>0&&o.enable(22),w.hasPositionAttribute&&o.enable(23),x.push(o.mask)}function y(x){let w=d[x.type],L;if(w){let C=Gi[w];L=yg.clone(C.uniforms)}else L=x.uniforms;return L}function T(x,w){let L=h.get(w);return L!==void 0?++L.usedTimes:(L=new Yb(i,w,x,s),c.push(L),h.set(w,L)),L}function M(x){if(--x.usedTimes===0){let w=c.indexOf(x);c[w]=c[c.length-1],c.pop(),h.delete(x.cacheKey),x.destroy()}}function S(x){l.remove(x)}function b(){l.dispose()}return{getParameters:p,getProgramCacheKey:_,getUniforms:y,acquireProgram:T,releaseProgram:M,releaseShaderCache:S,programs:c,dispose:b}}function Jb(){let i=new WeakMap;function e(o){return i.has(o)}function t(o){let l=i.get(o);return l===void 0&&(l={},i.set(o,l)),l}function n(o){i.delete(o)}function s(o,l,a){i.get(o)[l]=a}function r(){i=new WeakMap}return{has:e,get:t,remove:n,update:s,dispose:r}}function jb(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function zg(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function Hg(){let i=[],e=0,t=[],n=[],s=[];function r(){e=0,t.length=0,n.length=0,s.length=0}function o(d){let f=0;return d.isInstancedMesh&&(f+=2),d.isSkinnedMesh&&(f+=1),f}function l(d,f,p,_,m,g){let y=i[e];return y===void 0?(y={id:d.id,object:d,geometry:f,material:p,materialVariant:o(d),groupOrder:_,renderOrder:d.renderOrder,z:m,group:g},i[e]=y):(y.id=d.id,y.object=d,y.geometry=f,y.material=p,y.materialVariant=o(d),y.groupOrder=_,y.renderOrder=d.renderOrder,y.z=m,y.group=g),e++,y}function a(d,f,p,_,m,g,y){y.reversedDepth===!0&&(m=-m);let T=l(d,f,p,_,m,g);p.transmission>0?n.push(T):p.transparent===!0?s.push(T):t.push(T)}function c(d,f,p,_,m,g){let y=l(d,f,p,_,m,g);p.transmission>0?n.unshift(y):p.transparent===!0?s.unshift(y):t.unshift(y)}function h(d,f){t.length>1&&t.sort(d||jb),n.length>1&&n.sort(f||zg),s.length>1&&s.sort(f||zg)}function u(){for(let d=e,f=i.length;d<f;d++){let p=i[d];if(p.id===null)break;p.id=null,p.object=null,p.geometry=null,p.material=null,p.group=null}}return{opaque:t,transmissive:n,transparent:s,init:r,push:a,unshift:c,finish:u,sort:h}}function Qb(){let i=new WeakMap;function e(n,s){let r=i.get(n),o;return r===void 0?(o=new Hg,i.set(n,[o])):s>=r.length?(o=new Hg,r.push(o)):o=r[s],o}function t(){i=new WeakMap}return{get:e,dispose:t}}function eS(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new N,color:new Oe};break;case"SpotLight":t={position:new N,direction:new N,color:new Oe,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new N,color:new Oe,distance:0,decay:0};break;case"HemisphereLight":t={direction:new N,skyColor:new Oe,groundColor:new Oe};break;case"RectAreaLight":t={color:new Oe,position:new N,halfWidth:new N,halfHeight:new N};break}return i[e.id]=t,t}}}function tS(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ne};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ne};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new ne,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var nS=0;function iS(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function sS(i){let e=new eS,t=tS(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new N,r=new Ge,o=new Ge;function l(c){let h=0,u=0,d=0,f=0,p=0,_=0,m=0,g=0,y=0,T=0,M=0,S=0,b=0,x=0,w=0,L=0;c.sort(iS);for(let U=0,I=c.length;U<I;U++){let D=c[U],k=D.color,B=D.intensity,K=D.distance,G=null;if(D.shadow&&D.shadow.map&&(D.shadow.map.texture.format===Es?G=D.shadow.map.texture:G=D.shadow.map.depthTexture||D.shadow.map.texture),D.isAmbientLight)h+=k.r*B,u+=k.g*B,d+=k.b*B;else if(D.isSunLight){let Q=e.get(D);if(Q.color.copy(D.color).multiplyScalar(D.intensity),D.castShadow){let X=D.shadow,ee=t.get(D);ee.shadowIntensity=X.intensity,ee.shadowBias=X.bias,ee.shadowNormalBias=X.normalBias,ee.shadowRadius=X.radius,ee.shadowMapSize.copy(X.mapSize).multiply(X.getFrameExtents()),n.sunShadow[p]=ee,n.sunShadowMap[p]=G;let de=X.getViewportCount();for(let Te=0;Te<de;Te++)n.sunShadowMatrix[_+Te]=X.getMatrix(Te),n.sunShadowCascade[_+Te]=X._cascadeData[Te];_+=de,p++}n.sun[f]=Q,f++}else if(D.isDirectionalLight){let Q=e.get(D);if(Q.color.copy(D.color).multiplyScalar(D.intensity),D.castShadow){let X=D.shadow,ee=t.get(D);ee.shadowIntensity=X.intensity,ee.shadowBias=X.bias,ee.shadowNormalBias=X.normalBias,ee.shadowRadius=X.radius,ee.shadowMapSize=X.mapSize,n.directionalShadow[m]=ee,n.directionalShadowMap[m]=G,n.directionalShadowMatrix[m]=D.shadow.matrix,S++}n.directional[m]=Q,m++}else if(D.isSpotLight){let Q=e.get(D);Q.position.setFromMatrixPosition(D.matrixWorld),Q.color.copy(k).multiplyScalar(B),Q.distance=K,Q.coneCos=Math.cos(D.angle),Q.penumbraCos=Math.cos(D.angle*(1-D.penumbra)),Q.decay=D.decay,n.spot[y]=Q;let X=D.shadow;if(D.map&&(n.spotLightMap[w]=D.map,w++,X.updateMatrices(D),D.castShadow&&L++),n.spotLightMatrix[y]=X.matrix,D.castShadow){let ee=t.get(D);ee.shadowIntensity=X.intensity,ee.shadowBias=X.bias,ee.shadowNormalBias=X.normalBias,ee.shadowRadius=X.radius,ee.shadowMapSize=X.mapSize,n.spotShadow[y]=ee,n.spotShadowMap[y]=G,x++}y++}else if(D.isRectAreaLight){let Q=e.get(D);Q.color.copy(k).multiplyScalar(B),Q.halfWidth.set(D.width*.5,0,0),Q.halfHeight.set(0,D.height*.5,0),n.rectArea[T]=Q,T++}else if(D.isPointLight){let Q=e.get(D);if(Q.color.copy(D.color).multiplyScalar(D.intensity),Q.distance=D.distance,Q.decay=D.decay,D.castShadow){let X=D.shadow,ee=t.get(D);ee.shadowIntensity=X.intensity,ee.shadowBias=X.bias,ee.shadowNormalBias=X.normalBias,ee.shadowRadius=X.radius,ee.shadowMapSize=X.mapSize,ee.shadowCameraNear=X.camera.near,ee.shadowCameraFar=X.camera.far,n.pointShadow[g]=ee,n.pointShadowMap[g]=G,n.pointShadowMatrix[g]=D.shadow.matrix,b++}n.point[g]=Q,g++}else if(D.isHemisphereLight){let Q=e.get(D);Q.skyColor.copy(D.color).multiplyScalar(B),Q.groundColor.copy(D.groundColor).multiplyScalar(B),n.hemi[M]=Q,M++}}T>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=be.LTC_FLOAT_1,n.rectAreaLTC2=be.LTC_FLOAT_2):(n.rectAreaLTC1=be.LTC_HALF_1,n.rectAreaLTC2=be.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=u,n.ambient[2]=d;let C=n.hash;(C.sunLength!==f||C.directionalLength!==m||C.pointLength!==g||C.spotLength!==y||C.rectAreaLength!==T||C.hemiLength!==M||C.numSunShadows!==p||C.numDirectionalShadows!==S||C.numPointShadows!==b||C.numSpotShadows!==x||C.numSpotMaps!==w)&&(n.sun.length=f,n.directional.length=m,n.spot.length=y,n.rectArea.length=T,n.point.length=g,n.hemi.length=M,n.sunShadow.length=p,n.sunShadowMap.length=p,n.sunShadowMatrix.length=_,n.sunShadowCascade.length=_,n.directionalShadow.length=S,n.directionalShadowMap.length=S,n.directionalShadowMatrix.length=S,n.pointShadow.length=b,n.pointShadowMap.length=b,n.pointShadowMatrix.length=b,n.spotShadow.length=x,n.spotShadowMap.length=x,n.spotLightMatrix.length=x+w-L,n.spotLightMap.length=w,n.numSpotLightShadowsWithMaps=L,C.sunLength=f,C.directionalLength=m,C.pointLength=g,C.spotLength=y,C.rectAreaLength=T,C.hemiLength=M,C.numSunShadows=p,C.numDirectionalShadows=S,C.numPointShadows=b,C.numSpotShadows=x,C.numSpotMaps=w,n.version=nS++)}function a(c,h){let u=0,d=0,f=0,p=0,_=0,m=0,g=h.matrixWorldInverse;for(let y=0,T=c.length;y<T;y++){let M=c[y];if(M.isSunLight){let S=n.sun[u];S.direction.setFromMatrixPosition(M.matrixWorld),S.direction.transformDirection(g),u++}else if(M.isDirectionalLight){let S=n.directional[d];S.direction.setFromMatrixPosition(M.matrixWorld),s.setFromMatrixPosition(M.target.matrixWorld),S.direction.sub(s),S.direction.transformDirection(g),d++}else if(M.isSpotLight){let S=n.spot[p];S.position.setFromMatrixPosition(M.matrixWorld),S.position.applyMatrix4(g),S.direction.setFromMatrixPosition(M.matrixWorld),s.setFromMatrixPosition(M.target.matrixWorld),S.direction.sub(s),S.direction.transformDirection(g),p++}else if(M.isRectAreaLight){let S=n.rectArea[_];S.position.setFromMatrixPosition(M.matrixWorld),S.position.applyMatrix4(g),o.identity(),r.copy(M.matrixWorld),r.premultiply(g),o.extractRotation(r),S.halfWidth.set(M.width*.5,0,0),S.halfHeight.set(0,M.height*.5,0),S.halfWidth.applyMatrix4(o),S.halfHeight.applyMatrix4(o),_++}else if(M.isPointLight){let S=n.point[f];S.position.setFromMatrixPosition(M.matrixWorld),S.position.applyMatrix4(g),f++}else if(M.isHemisphereLight){let S=n.hemi[m];S.direction.setFromMatrixPosition(M.matrixWorld),S.direction.transformDirection(g),m++}}}return{setup:l,setupView:a,state:n}}function Gg(i){let e=new sS(i),t=[],n=[],s=[];function r(u){h.camera=u,t.length=0,n.length=0,s.length=0}function o(u){u.isLightProbeGrid?s.push(u):t.push(u)}function l(u){n.push(u)}function a(){e.setup(t),s.sort((u,d)=>u.priority-d.priority||u.id-d.id)}function c(u){e.setupView(t,u)}let h={lightsArray:t,shadowsArray:n,lightProbeGridArray:s,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:h,setupLights:a,setupLightsView:c,pushLight:o,pushShadow:l}}function rS(i){let e=new WeakMap;function t(s,r=0){let o=e.get(s),l;return o===void 0?(l=new Gg(i),e.set(s,[l])):r>=o.length?(l=new Gg(i),o.push(l)):l=o[r],l}function n(){e=new WeakMap}return{get:t,dispose:n}}var oS=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,aS=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,lS=[new N(1,0,0),new N(-1,0,0),new N(0,1,0),new N(0,-1,0),new N(0,0,1),new N(0,0,-1)],cS=[new N(0,-1,0),new N(0,-1,0),new N(0,0,1),new N(0,0,-1),new N(0,-1,0),new N(0,-1,0)],Vg=new Ge,Xa=new N,Cd=new N;function hS(i,e,t){let n=new Ss,s=new ne,r=new ne,o=new st,l=new xc,a=new vc,c={},h=t.maxTextureSize,u={[kn]:pn,[pn]:kn,[an]:an},d=new Yn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new ne},radius:{value:4}},vertexShader:oS,fragmentShader:aS}),f=d.clone();f.defines.HORIZONTAL_PASS=1;let p=new Lt;p.setAttribute("position",new kt(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let _=new tt(p,d),m=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Ca;let g=this.type;this.render=function(b,x,w){if(m.enabled===!1||m.autoUpdate===!1&&m.needsUpdate===!1||b.length===0)return;this.type===Fm&&(Ne("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Ca);let L=i.getRenderTarget(),C=i.getActiveCubeFace(),U=i.getActiveMipmapLevel(),I=i.state;I.setBlending(or),I.buffers.depth.getReversed()===!0?I.buffers.color.setClear(0,0,0,0):I.buffers.color.setClear(1,1,1,1),I.buffers.depth.setTest(!0),I.setScissorTest(!1);let D=g!==this.type;D&&x.traverse(function(k){k.material&&(Array.isArray(k.material)?k.material.forEach(B=>B.needsUpdate=!0):k.material.needsUpdate=!0)});for(let k=0,B=b.length;k<B;k++){let K=b[k],G=K.shadow;if(G===void 0){Ne("WebGLShadowMap:",K,"has no shadow.");continue}if(G.autoUpdate===!1&&G.needsUpdate===!1)continue;s.copy(G.mapSize);let Q=G.getFrameExtents();s.multiply(Q),r.copy(G.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/Q.x),s.x=r.x*Q.x,G.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/Q.y),s.y=r.y*Q.y,G.mapSize.y=r.y));let X=i.state.buffers.depth.getReversed();if(G.camera._reversedDepth=X,G.map===null||D===!0){if(G.map!==null&&(G.map.depthTexture!==null&&(G.map.depthTexture.dispose(),G.map.depthTexture=null),G.map.dispose()),this.type===oo){if(K.isPointLight){Ne("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}G.map=new bn(s.x,s.y,{format:Es,type:Kn,minFilter:Yt,magFilter:Yt,generateMipmaps:!1}),G.map.texture.name=K.name+".shadowMap",G.map.depthTexture=new mi(s.x,s.y,mn),G.map.depthTexture.name=K.name+".shadowMapDepth",G.map.depthTexture.format=Ci,G.map.depthTexture.compareFunction=null,G.map.depthTexture.minFilter=Pt,G.map.depthTexture.magFilter=Pt}else K.isPointLight?(G.map=new Ya(s.x),G.map.depthTexture=new la(s.x,gi)):(G.map=new bn(s.x,s.y),G.map.depthTexture=new mi(s.x,s.y,gi)),G.map.depthTexture.name=K.name+".shadowMap",G.map.depthTexture.format=Ci,this.type===Ca?(G.map.depthTexture.compareFunction=X?gd:md,G.map.depthTexture.minFilter=Yt,G.map.depthTexture.magFilter=Yt):(G.map.depthTexture.compareFunction=null,G.map.depthTexture.minFilter=Pt,G.map.depthTexture.magFilter=Pt);G.camera.updateProjectionMatrix()}G.map.isWebGLCubeRenderTarget!==!0&&(G.map.width!==s.x||G.map.height!==s.y)&&G.map.setSize(s.x,s.y);let ee=G.map.isWebGLCubeRenderTarget?6:G.getViewportCount();K.isPointLight!==!0&&G.updateMatrices(K,w);let de=(G.camera.layers.mask&4294967294)!==0?G.camera.layers:w.layers;for(let Te=0;Te<ee;Te++){let je=G.getCamera(Te);if(K.isPointLight){let $=G.camera,ve=G.matrix,Ae=K.distance||$.far;Ae!==$.far&&($.far=Ae,$.updateProjectionMatrix()),Xa.setFromMatrixPosition(K.matrixWorld),$.position.copy(Xa),Cd.copy($.position),Cd.add(lS[Te]),$.up.copy(cS[Te]),$.lookAt(Cd),$.updateMatrixWorld(),ve.makeTranslation(-Xa.x,-Xa.y,-Xa.z),Vg.multiplyMatrices($.projectionMatrix,$.matrixWorldInverse),G._frustum.setFromProjectionMatrix(Vg,$.coordinateSystem,$.reversedDepth)}if(G.map.isWebGLCubeRenderTarget)i.setRenderTarget(G.map,Te),i.clear();else{Te===0&&(i.setRenderTarget(G.map),i.clear());let $=G.getViewport(Te);o.set(r.x*$.x,r.y*$.y,r.x*$.z,r.y*$.w),I.viewport(o)}n=G.getFrustum(Te),M(x,w,je,K,de,this.type)}G.isPointLightShadow!==!0&&this.type===oo&&y(G,w),G.needsUpdate=!1}g=this.type,m.needsUpdate=!1,i.setRenderTarget(L,C,U)};function y(b,x){let w=e.update(_);d.defines.VSM_SAMPLES!==b.blurSamples&&(d.defines.VSM_SAMPLES=b.blurSamples,f.defines.VSM_SAMPLES=b.blurSamples,d.needsUpdate=!0,f.needsUpdate=!0),b.mapPass===null?b.mapPass=new bn(s.x,s.y,{format:Es,type:Kn}):(b.mapPass.width!==b.map.width||b.mapPass.height!==b.map.height)&&b.mapPass.setSize(b.map.width,b.map.height),d.uniforms.shadow_pass.value=b.map.depthTexture,d.uniforms.resolution.value.set(b.map.width,b.map.height),d.uniforms.radius.value=b.radius,i.setRenderTarget(b.mapPass),i.clear(),i.renderBufferDirect(x,null,w,d,_,null),f.uniforms.shadow_pass.value=b.mapPass.texture,f.uniforms.resolution.value.set(b.map.width,b.map.height),f.uniforms.radius.value=b.radius,i.setRenderTarget(b.map),i.clear(),i.renderBufferDirect(x,null,w,f,_,null)}function T(b,x,w,L){let C=null,U=w.isPointLight===!0?b.customDistanceMaterial:b.customDepthMaterial;if(U!==void 0)C=U;else if(C=w.isPointLight===!0?a:l,i.localClippingEnabled&&x.clipShadows===!0&&Array.isArray(x.clippingPlanes)&&x.clippingPlanes.length!==0||x.displacementMap&&x.displacementScale!==0||x.alphaMap&&x.alphaTest>0||x.map&&x.alphaTest>0||x.alphaToCoverage===!0){let I=C.uuid,D=x.uuid,k=c[I];k===void 0&&(k={},c[I]=k);let B=k[D];B===void 0&&(B=C.clone(),k[D]=B,x.addEventListener("dispose",S)),C=B}if(C.visible=x.visible,C.wireframe=x.wireframe,L===oo?C.side=x.shadowSide!==null?x.shadowSide:x.side:C.side=x.shadowSide!==null?x.shadowSide:u[x.side],C.alphaMap=x.alphaMap,C.alphaTest=x.alphaToCoverage===!0?.5:x.alphaTest,C.map=x.map,C.clipShadows=x.clipShadows,C.clippingPlanes=x.clippingPlanes,C.clipIntersection=x.clipIntersection,C.displacementMap=x.displacementMap,C.displacementScale=x.displacementScale,C.displacementBias=x.displacementBias,C.wireframeLinewidth=x.wireframeLinewidth,C.linewidth=x.linewidth,w.isPointLight===!0&&C.isMeshDistanceMaterial===!0){let I=i.properties.get(C);I.light=w}return C}function M(b,x,w,L,C,U){if(b.visible===!1)return;if(b.layers.test(C)&&(b.isMesh||b.isLine||b.isPoints)&&(b.castShadow||b.receiveShadow&&U===oo)&&(!b.frustumCulled||b.intersectsFrustum(n))){b.modelViewMatrix.multiplyMatrices(w.matrixWorldInverse,b.matrixWorld);let k=e.update(b),B=b.material;if(Array.isArray(B)){let K=k.groups;for(let G=0,Q=K.length;G<Q;G++){let X=K[G],ee=B[X.materialIndex];if(ee&&ee.visible){let de=T(b,ee,L,U);b.onBeforeShadow(i,b,x,w,k,de,X),i.renderBufferDirect(w,null,k,de,b,X),b.onAfterShadow(i,b,x,w,k,de,X)}}}else if(B.visible){let K=T(b,B,L,U);b.onBeforeShadow(i,b,x,w,k,K,null),i.renderBufferDirect(w,null,k,K,b,null),b.onAfterShadow(i,b,x,w,k,K,null)}}let D=b.children;for(let k=0,B=D.length;k<B;k++)M(D[k],x,w,L,C,U)}function S(b){b.target.removeEventListener("dispose",S);for(let w in c){let L=c[w],C=b.target.uuid;C in L&&(L[C].dispose(),delete L[C])}}}function uS(i,e){function t(){let P=!1,Y=new st,se=null,oe=new st(0,0,0,0);return{setMask:function(xe){se!==xe&&!P&&(i.colorMask(xe,xe,xe,xe),se=xe)},setLocked:function(xe){P=xe},setClear:function(xe,ye,Ve,re,nt){nt===!0&&(xe*=re,ye*=re,Ve*=re),Y.set(xe,ye,Ve,re),oe.equals(Y)===!1&&(i.clearColor(xe,ye,Ve,re),oe.copy(Y))},reset:function(){P=!1,se=null,oe.set(-1,0,0,0)}}}function n(){let P=!1,Y=!1,se=null,oe=null,xe=null;return{setReversed:function(ye){if(Y!==ye){let Ve=e.get("EXT_clip_control");ye?Ve.clipControlEXT(Ve.LOWER_LEFT_EXT,Ve.ZERO_TO_ONE_EXT):Ve.clipControlEXT(Ve.LOWER_LEFT_EXT,Ve.NEGATIVE_ONE_TO_ONE_EXT),Y=ye;let re=xe;xe=null,this.setClear(re)}},getReversed:function(){return Y},setTest:function(ye){ye?_e(i.DEPTH_TEST):ke(i.DEPTH_TEST)},setMask:function(ye){se!==ye&&!P&&(i.depthMask(ye),se=ye)},setFunc:function(ye){if(Y&&(ye=pg[ye]),oe!==ye){switch(ye){case Zl:i.depthFunc(i.NEVER);break;case Jl:i.depthFunc(i.ALWAYS);break;case jl:i.depthFunc(i.LESS);break;case Fr:i.depthFunc(i.LEQUAL);break;case Ql:i.depthFunc(i.EQUAL);break;case ec:i.depthFunc(i.GEQUAL);break;case tc:i.depthFunc(i.GREATER);break;case nc:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}oe=ye}},setLocked:function(ye){P=ye},setClear:function(ye){xe!==ye&&(xe=ye,Y&&(ye=1-ye),i.clearDepth(ye))},reset:function(){P=!1,se=null,oe=null,xe=null,Y=!1}}}function s(){let P=!1,Y=null,se=null,oe=null,xe=null,ye=null,Ve=null,re=null,nt=null;return{setTest:function(Le){P||(Le?_e(i.STENCIL_TEST):ke(i.STENCIL_TEST))},setMask:function(Le){Y!==Le&&!P&&(i.stencilMask(Le),Y=Le)},setFunc:function(Le,Me,ot){(se!==Le||oe!==Me||xe!==ot)&&(i.stencilFunc(Le,Me,ot),se=Le,oe=Me,xe=ot)},setOp:function(Le,Me,ot){(ye!==Le||Ve!==Me||re!==ot)&&(i.stencilOp(Le,Me,ot),ye=Le,Ve=Me,re=ot)},setLocked:function(Le){P=Le},setClear:function(Le){nt!==Le&&(i.clearStencil(Le),nt=Le)},reset:function(){P=!1,Y=null,se=null,oe=null,xe=null,ye=null,Ve=null,re=null,nt=null}}}let r=new t,o=new n,l=new s,a={},c=new WeakMap,h={},u={},d={},f=new WeakMap,p=[],_=null,m=!1,g=null,y=null,T=null,M=null,S=null,b=null,x=null,w=new Oe(0,0,0),L=0,C=!1,U=null,I=null,D=null,k=null,B=null,K=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),G=!1,Q=0,X=i.getParameter(i.VERSION);X.indexOf("WebGL")!==-1?(Q=parseFloat(/^WebGL (\d)/.exec(X)[1]),G=Q>=1):X.indexOf("OpenGL ES")!==-1&&(Q=parseFloat(/^OpenGL ES (\d)/.exec(X)[1]),G=Q>=2);let ee=null,de={},Te=i.getParameter(i.SCISSOR_BOX),je=i.getParameter(i.VIEWPORT),$=new st().fromArray(Te),ve=new st().fromArray(je);function Ae(P,Y,se,oe){let xe=new Uint8Array(4),ye=i.createTexture();i.bindTexture(P,ye),i.texParameteri(P,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(P,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Ve=0;Ve<se;Ve++)P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY?i.texImage3D(Y,0,i.RGBA,1,1,oe,0,i.RGBA,i.UNSIGNED_BYTE,xe):i.texImage2D(Y+Ve,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,xe);return ye}let Fe={};Fe[i.TEXTURE_2D]=Ae(i.TEXTURE_2D,i.TEXTURE_2D,1),Fe[i.TEXTURE_CUBE_MAP]=Ae(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),Fe[i.TEXTURE_2D_ARRAY]=Ae(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),Fe[i.TEXTURE_3D]=Ae(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),o.setClear(1),l.setClear(0),_e(i.DEPTH_TEST),o.setFunc(Fr),ge(!1),et($u),_e(i.CULL_FACE),ae(or);function _e(P){h[P]!==!0&&(i.enable(P),h[P]=!0)}function ke(P){h[P]!==!1&&(i.disable(P),h[P]=!1)}function Bt(P,Y){return P===i.FRAMEBUFFER?d[i.DRAW_FRAMEBUFFER]===Y&&d[i.READ_FRAMEBUFFER]===Y?!1:(i.bindFramebuffer(i.FRAMEBUFFER,Y),d[i.DRAW_FRAMEBUFFER]=Y,d[i.READ_FRAMEBUFFER]=Y,!0):d[P]===Y?!1:(i.bindFramebuffer(P,Y),d[P]=Y,!0)}function Be(P){return P===i.FRAMEBUFFER&&(P=i.DRAW_FRAMEBUFFER),d[P]||null}function lt(P,Y){let se=p,oe=!1;if(P){se=f.get(Y),se===void 0&&(se=[],f.set(Y,se));let xe=P.textures;if(se.length!==xe.length||se[0]!==i.COLOR_ATTACHMENT0){for(let ye=0,Ve=xe.length;ye<Ve;ye++)se[ye]=i.COLOR_ATTACHMENT0+ye;se.length=xe.length,oe=!0}}else se[0]!==i.BACK&&(se[0]=i.BACK,oe=!0);oe&&i.drawBuffers(se)}function vt(P){return _!==P?(i.useProgram(P),_=P,!0):!1}let te={[Fi]:i.FUNC_ADD,[km]:i.FUNC_SUBTRACT,[Bm]:i.FUNC_REVERSE_SUBTRACT};te[zm]=i.MIN,te[Hm]=i.MAX;let he={[Pa]:i.ZERO,[ar]:i.ONE,[Gm]:i.SRC_COLOR,[La]:i.SRC_ALPHA,[Km]:i.SRC_ALPHA_SATURATE,[qm]:i.DST_COLOR,[Wm]:i.DST_ALPHA,[Vm]:i.ONE_MINUS_SRC_COLOR,[Na]:i.ONE_MINUS_SRC_ALPHA,[Ym]:i.ONE_MINUS_DST_COLOR,[Xm]:i.ONE_MINUS_DST_ALPHA,[$m]:i.CONSTANT_COLOR,[Zm]:i.ONE_MINUS_CONSTANT_COLOR,[Jm]:i.CONSTANT_ALPHA,[jm]:i.ONE_MINUS_CONSTANT_ALPHA};function ae(P,Y,se,oe,xe,ye,Ve,re,nt,Le){if(P===or){m===!0&&(ke(i.BLEND),m=!1);return}if(m===!1&&(_e(i.BLEND),m=!0),P!==Ia){if(P!==g||Le!==C){if((y!==Fi||S!==Fi)&&(i.blendEquation(i.FUNC_ADD),y=Fi,S=Fi),Le)switch(P){case ao:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Zu:i.blendFunc(i.ONE,i.ONE);break;case Ju:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case ju:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:He("WebGLState: Invalid blending: ",P);break}else switch(P){case ao:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case Zu:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case Ju:He("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case ju:He("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:He("WebGLState: Invalid blending: ",P);break}T=null,M=null,b=null,x=null,w.set(0,0,0),L=0,g=P,C=Le}return}xe=xe||Y,ye=ye||se,Ve=Ve||oe,(Y!==y||xe!==S)&&(i.blendEquationSeparate(te[Y],te[xe]),y=Y,S=xe),(se!==T||oe!==M||ye!==b||Ve!==x)&&(i.blendFuncSeparate(he[se],he[oe],he[ye],he[Ve]),T=se,M=oe,b=ye,x=Ve),(re.equals(w)===!1||nt!==L)&&(i.blendColor(re.r,re.g,re.b,nt),w.copy(re),L=nt),g=P,C=!1}function Ee(P,Y){P.side===an?ke(i.CULL_FACE):_e(i.CULL_FACE);let se=P.side===pn;Y&&(se=!se),ge(se),P.blending===ao&&P.transparent===!1?ae(or):ae(P.blending,P.blendEquation,P.blendSrc,P.blendDst,P.blendEquationAlpha,P.blendSrcAlpha,P.blendDstAlpha,P.blendColor,P.blendAlpha,P.premultipliedAlpha),o.setFunc(P.depthFunc),o.setTest(P.depthTest),o.setMask(P.depthWrite),r.setMask(P.colorWrite);let oe=P.stencilWrite;l.setTest(oe),oe&&(l.setMask(P.stencilWriteMask),l.setFunc(P.stencilFunc,P.stencilRef,P.stencilFuncMask),l.setOp(P.stencilFail,P.stencilZFail,P.stencilZPass)),ut(P.polygonOffset,P.polygonOffsetFactor,P.polygonOffsetUnits),P.alphaToCoverage===!0?_e(i.SAMPLE_ALPHA_TO_COVERAGE):ke(i.SAMPLE_ALPHA_TO_COVERAGE)}function ge(P){U!==P&&(P?i.frontFace(i.CW):i.frontFace(i.CCW),U=P)}function et(P){P!==Um?(_e(i.CULL_FACE),P!==I&&(P===$u?i.cullFace(i.BACK):P===Om?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):ke(i.CULL_FACE),I=P}function De(P){P!==D&&(G&&i.lineWidth(P),D=P)}function ut(P,Y,se){P?(_e(i.POLYGON_OFFSET_FILL),(k!==Y||B!==se)&&(k=Y,B=se,o.getReversed()&&(Y=-Y,se=-se),i.polygonOffset(Y,se))):ke(i.POLYGON_OFFSET_FILL)}function gt(P){P?_e(i.SCISSOR_TEST):ke(i.SCISSOR_TEST)}function St(P){P===void 0&&(P=i.TEXTURE0+K-1),ee!==P&&(i.activeTexture(P),ee=P)}function F(P,Y,se){se===void 0&&(ee===null?se=i.TEXTURE0+K-1:se=ee);let oe=de[se];oe===void 0&&(oe={type:void 0,texture:void 0},de[se]=oe),(oe.type!==P||oe.texture!==Y)&&(ee!==se&&(i.activeTexture(se),ee=se),i.bindTexture(P,Y||Fe[P]),oe.type=P,oe.texture=Y)}function Jt(){let P=de[ee];P!==void 0&&P.type!==void 0&&(i.bindTexture(P.type,null),P.type=void 0,P.texture=void 0)}function dt(){try{i.compressedTexImage2D(...arguments)}catch(P){He("WebGLState:",P)}}function Nt(){try{i.compressedTexImage3D(...arguments)}catch(P){He("WebGLState:",P)}}function le(){try{i.texSubImage2D(...arguments)}catch(P){He("WebGLState:",P)}}function Xt(){try{i.texSubImage3D(...arguments)}catch(P){He("WebGLState:",P)}}function ze(){try{i.compressedTexSubImage2D(...arguments)}catch(P){He("WebGLState:",P)}}function $e(){try{i.compressedTexSubImage3D(...arguments)}catch(P){He("WebGLState:",P)}}function R(){try{i.texStorage2D(...arguments)}catch(P){He("WebGLState:",P)}}function E(){try{i.texStorage3D(...arguments)}catch(P){He("WebGLState:",P)}}function z(){try{i.texImage2D(...arguments)}catch(P){He("WebGLState:",P)}}function ie(){try{i.texImage3D(...arguments)}catch(P){He("WebGLState:",P)}}function j(P){return u[P]!==void 0?u[P]:i.getParameter(P)}function ce(P,Y){u[P]!==Y&&(i.pixelStorei(P,Y),u[P]=Y)}function fe(P){$.equals(P)===!1&&(i.scissor(P.x,P.y,P.z,P.w),$.copy(P))}function Z(P){ve.equals(P)===!1&&(i.viewport(P.x,P.y,P.z,P.w),ve.copy(P))}function J(P,Y){let se=c.get(Y);se===void 0&&(se=new WeakMap,c.set(Y,se));let oe=se.get(P);oe===void 0&&(oe=i.getUniformBlockIndex(Y,P.name),i.uniformBlockBinding(Y,oe,oe),se.set(P,oe))}function ue(P,Y,se){let xe=c.get(Y).get(P);a[xe]!==se&&(i.bindBufferBase(i.UNIFORM_BUFFER,xe,se),a[xe]=se)}function Re(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),o.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),h={},u={},ee=null,de={},d={},a={},f=new WeakMap,p=[],_=null,m=!1,g=null,y=null,T=null,M=null,S=null,b=null,x=null,w=new Oe(0,0,0),L=0,C=!1,U=null,I=null,D=null,k=null,B=null,$.set(0,0,i.canvas.width,i.canvas.height),ve.set(0,0,i.canvas.width,i.canvas.height),r.reset(),o.reset(),l.reset()}return{buffers:{color:r,depth:o,stencil:l},enable:_e,disable:ke,bindFramebuffer:Bt,getBoundFramebuffer:Be,drawBuffers:lt,useProgram:vt,setBlending:ae,setMaterial:Ee,setFlipSided:ge,setCullFace:et,setLineWidth:De,setPolygonOffset:ut,setScissorTest:gt,activeTexture:St,bindTexture:F,unbindTexture:Jt,compressedTexImage2D:dt,compressedTexImage3D:Nt,texImage2D:z,texImage3D:ie,pixelStorei:ce,getParameter:j,updateUBOMapping:J,uniformBlockBinding:ue,texStorage2D:R,texStorage3D:E,texSubImage2D:le,texSubImage3D:Xt,compressedTexSubImage2D:ze,compressedTexSubImage3D:$e,scissor:fe,viewport:Z,reset:Re}}function dS(i,e,t,n,s,r,o){let l=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,a=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),c=new ne,h=new WeakMap,u=new Set,d,f=new WeakMap,p=new Set,_=new FinalizationRegistry(R=>p.delete(R)),m=!1;try{m=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function g(R,E){return m?new OffscreenCanvas(R,E):zr("canvas")}function y(R,E,z){let ie=1,j=$e(R);if((j.width>z||j.height>z)&&(ie=z/Math.max(j.width,j.height)),ie<1)if(typeof HTMLImageElement<"u"&&R instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&R instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&R instanceof ImageBitmap||typeof VideoFrame<"u"&&R instanceof VideoFrame){let ce=Math.floor(ie*j.width),fe=Math.floor(ie*j.height);d===void 0&&(d=g(ce,fe));let Z=E?g(ce,fe):d;return Z.width=ce,Z.height=fe,Z.getContext("2d").drawImage(R,0,0,ce,fe),Ne("WebGLRenderer: Texture has been resized from ("+j.width+"x"+j.height+") to ("+ce+"x"+fe+")."),Z}else return"data"in R&&Ne("WebGLRenderer: Image in DataTexture is too big ("+j.width+"x"+j.height+")."),R;return R}function T(R){return R.type===mn&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:R.generateMipmaps}function M(R){i.generateMipmap(R)}function S(R){return R.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:R.isWebGL3DRenderTarget?i.TEXTURE_3D:R.isWebGLArrayRenderTarget||R.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function b(R,E,z,ie,j,ce=!1){if(R!==null){if(i[R]!==void 0)return i[R];Ne("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+R+"'")}let fe;ie&&(fe=e.get("EXT_texture_norm16"),fe||Ne("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let Z=E;if(E===i.RED&&(z===i.FLOAT&&(Z=i.R32F),z===i.HALF_FLOAT&&(Z=i.R16F),z===i.UNSIGNED_BYTE&&(Z=i.R8),z===i.UNSIGNED_SHORT&&fe&&(Z=fe.R16_EXT),z===i.SHORT&&fe&&(Z=fe.R16_SNORM_EXT)),E===i.RED_INTEGER&&(z===i.UNSIGNED_BYTE&&(Z=i.R8UI),z===i.UNSIGNED_SHORT&&(Z=i.R16UI),z===i.UNSIGNED_INT&&(Z=i.R32UI),z===i.BYTE&&(Z=i.R8I),z===i.SHORT&&(Z=i.R16I),z===i.INT&&(Z=i.R32I)),E===i.RG&&(z===i.FLOAT&&(Z=i.RG32F),z===i.HALF_FLOAT&&(Z=i.RG16F),z===i.UNSIGNED_BYTE&&(Z=i.RG8),z===i.UNSIGNED_SHORT&&fe&&(Z=fe.RG16_EXT),z===i.SHORT&&fe&&(Z=fe.RG16_SNORM_EXT)),E===i.RG_INTEGER&&(z===i.UNSIGNED_BYTE&&(Z=i.RG8UI),z===i.UNSIGNED_SHORT&&(Z=i.RG16UI),z===i.UNSIGNED_INT&&(Z=i.RG32UI),z===i.BYTE&&(Z=i.RG8I),z===i.SHORT&&(Z=i.RG16I),z===i.INT&&(Z=i.RG32I)),E===i.RGB_INTEGER&&(z===i.UNSIGNED_BYTE&&(Z=i.RGB8UI),z===i.UNSIGNED_SHORT&&(Z=i.RGB16UI),z===i.UNSIGNED_INT&&(Z=i.RGB32UI),z===i.BYTE&&(Z=i.RGB8I),z===i.SHORT&&(Z=i.RGB16I),z===i.INT&&(Z=i.RGB32I)),E===i.RGBA_INTEGER&&(z===i.UNSIGNED_BYTE&&(Z=i.RGBA8UI),z===i.UNSIGNED_SHORT&&(Z=i.RGBA16UI),z===i.UNSIGNED_INT&&(Z=i.RGBA32UI),z===i.BYTE&&(Z=i.RGBA8I),z===i.SHORT&&(Z=i.RGBA16I),z===i.INT&&(Z=i.RGBA32I)),E===i.RGB&&(z===i.UNSIGNED_SHORT&&fe&&(Z=fe.RGB16_EXT),z===i.SHORT&&fe&&(Z=fe.RGB16_SNORM_EXT),z===i.UNSIGNED_INT_5_9_9_9_REV&&(Z=i.RGB9_E5),z===i.UNSIGNED_INT_10F_11F_11F_REV&&(Z=i.R11F_G11F_B10F)),E===i.RGBA){let J=ce?Qo:ct.getTransfer(j);z===i.FLOAT&&(Z=i.RGBA32F),z===i.HALF_FLOAT&&(Z=i.RGBA16F),z===i.UNSIGNED_BYTE&&(Z=J===At?i.SRGB8_ALPHA8:i.RGBA8),z===i.UNSIGNED_SHORT&&fe&&(Z=fe.RGBA16_EXT),z===i.SHORT&&fe&&(Z=fe.RGBA16_SNORM_EXT),z===i.UNSIGNED_SHORT_4_4_4_4&&(Z=i.RGBA4),z===i.UNSIGNED_SHORT_5_5_5_1&&(Z=i.RGB5_A1)}return(Z===i.R16F||Z===i.R32F||Z===i.RG16F||Z===i.RG32F||Z===i.RGBA16F||Z===i.RGBA32F)&&e.get("EXT_color_buffer_float"),Z}function x(R,E){let z;return R?E===null||E===gi||E===lr?z=i.DEPTH24_STENCIL8:E===mn?z=i.DEPTH32F_STENCIL8:E===co&&(z=i.DEPTH24_STENCIL8,Ne("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):E===null||E===gi||E===lr?z=i.DEPTH_COMPONENT24:E===mn?z=i.DEPTH_COMPONENT32F:E===co&&(z=i.DEPTH_COMPONENT16),z}function w(R,E){return T(R)===!0||R.isFramebufferTexture&&R.minFilter!==Pt&&R.minFilter!==Yt?Math.log2(Math.max(E.width,E.height))+1:R.mipmaps.length>0?R.mipmaps.length:R.isCompressedTexture&&Array.isArray(R.image)?E.mipmaps.length:1}function L(R){let E=new WeakRef(R);n.get(R).__ref=E,p.add(E),_.register(R,E,E)}function C(R){let E=n.get(R).__ref;E!==void 0&&(p.delete(E),_.unregister(E))}function U(R){D(R.target)}function I(R){k(R.target)}function D(R){R.removeEventListener("dispose",U),C(R),K(R),R.isVideoTexture&&h.delete(R),R.isHTMLTexture&&u.delete(R)}function k(R){R.removeEventListener("dispose",I),C(R),Q(R)}function B(){for(let R of p){let E=R.deref();E!==void 0&&(E.isRenderTarget===!0?k(E):D(E))}p.clear(),u.clear()}function K(R){let E=n.get(R);if(E.__webglInit===void 0)return;let z=R.source,ie=f.get(z);if(ie){let j=ie[E.__cacheKey];j.usedTimes--,j.usedTimes===0&&G(R),Object.keys(ie).length===0&&f.delete(z)}n.remove(R)}function G(R){let E=n.get(R);i.deleteTexture(E.__webglTexture);let z=R.source,ie=f.get(z);delete ie[E.__cacheKey],o.memory.textures--}function Q(R){let E=n.get(R);E.__depthDisposeCallback&&E.__depthDisposeCallback();let z=R.depthTexture;if(z&&z.renderTarget===R&&D(z),R.isWebGLCubeRenderTarget)for(let j=0;j<6;j++){if(Array.isArray(E.__webglFramebuffer[j]))for(let ce=0;ce<E.__webglFramebuffer[j].length;ce++)i.deleteFramebuffer(E.__webglFramebuffer[j][ce]);else i.deleteFramebuffer(E.__webglFramebuffer[j]);E.__webglDepthbuffer&&i.deleteRenderbuffer(E.__webglDepthbuffer[j])}else{if(Array.isArray(E.__webglFramebuffer))for(let j=0;j<E.__webglFramebuffer.length;j++)i.deleteFramebuffer(E.__webglFramebuffer[j]);else i.deleteFramebuffer(E.__webglFramebuffer);if(E.__webglDepthbuffer&&i.deleteRenderbuffer(E.__webglDepthbuffer),E.__webglMultisampledFramebuffer&&i.deleteFramebuffer(E.__webglMultisampledFramebuffer),E.__webglColorRenderbuffer)for(let j=0;j<E.__webglColorRenderbuffer.length;j++)E.__webglColorRenderbuffer[j]&&i.deleteRenderbuffer(E.__webglColorRenderbuffer[j]);E.__webglDepthRenderbuffer&&i.deleteRenderbuffer(E.__webglDepthRenderbuffer)}let ie=R.textures;for(let j=0,ce=ie.length;j<ce;j++){let fe=n.get(ie[j]);fe.__webglTexture&&(i.deleteTexture(fe.__webglTexture),o.memory.textures--),n.remove(ie[j])}n.remove(R)}let X=0;function ee(){X=0}function de(){return X}function Te(R){X=R}function je(){let R=X;return R>=s.maxTextures&&Ne("WebGLTextures: Trying to use "+(R+1)+" texture units while this GPU supports only "+s.maxTextures),X+=1,R}function $(R){let E=[];return E.push(R.wrapS),E.push(R.wrapT),E.push(R.wrapR||0),E.push(R.magFilter),E.push(R.minFilter),E.push(R.anisotropy),E.push(R.internalFormat),E.push(R.format),E.push(R.type),E.push(R.generateMipmaps),E.push(R.mipmapsAutoUpdate),E.push(R.premultiplyAlpha),E.push(R.flipY),E.push(R.unpackAlignment),E.push(R.colorSpace),E.join()}function ve(R,E){let z=n.get(R);if(R.isVideoTexture&&Xt(R),R.isRenderTargetTexture===!1&&R.isExternalTexture!==!0&&R.version>0&&z.__version!==R.version){let ie=R.image;if(ie===null)Ne("WebGLRenderer: Texture marked for update but no image data found.");else if(ie.complete===!1)Ne("WebGLRenderer: Texture marked for update but image is incomplete");else{ae(z,R,E);return}}else R.isExternalTexture&&(z.__webglTexture=R.sourceTexture?R.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,z.__webglTexture,i.TEXTURE0+E)}function Ae(R,E){let z=n.get(R);if(R.isRenderTargetTexture===!1&&R.version>0&&z.__version!==R.version){ae(z,R,E);return}else R.isExternalTexture&&(z.__webglTexture=R.sourceTexture?R.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,z.__webglTexture,i.TEXTURE0+E)}function Fe(R,E){let z=n.get(R);if(R.isRenderTargetTexture===!1&&R.version>0&&z.__version!==R.version){ae(z,R,E);return}t.bindTexture(i.TEXTURE_3D,z.__webglTexture,i.TEXTURE0+E)}function _e(R,E){let z=n.get(R);if(R.version>0&&z.__version!==R.version){Ee(z,R,E);return}t.bindTexture(i.TEXTURE_CUBE_MAP,z.__webglTexture,i.TEXTURE0+E)}let ke={[Ms]:i.REPEAT,[jn]:i.CLAMP_TO_EDGE,[kr]:i.MIRRORED_REPEAT},Bt={[Pt]:i.NEAREST,[lo]:i.NEAREST_MIPMAP_NEAREST,[Oa]:i.NEAREST_MIPMAP_LINEAR,[Yt]:i.LINEAR,[Ac]:i.LINEAR_MIPMAP_NEAREST,[Bi]:i.LINEAR_MIPMAP_LINEAR},Be={[og]:i.NEVER,[xd]:i.ALWAYS,[ag]:i.LESS,[md]:i.LEQUAL,[lg]:i.EQUAL,[gd]:i.GEQUAL,[cg]:i.GREATER,[hg]:i.NOTEQUAL};function lt(R,E){let z=E.magFilter,ie=E.minFilter;if(E.type===mn&&E.format!==Ci&&E.format!==zi&&e.has("OES_texture_float_linear")===!1&&((z!==Pt||ie!==Pt&&ie!==lo)&&ei("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),z=Pt,ie=ie!==Pt&&ie!==Yt&&E.mipmaps.length>0?lo:Pt),i.texParameteri(R,i.TEXTURE_WRAP_S,ke[E.wrapS]),i.texParameteri(R,i.TEXTURE_WRAP_T,ke[E.wrapT]),(R===i.TEXTURE_3D||R===i.TEXTURE_2D_ARRAY)&&i.texParameteri(R,i.TEXTURE_WRAP_R,ke[E.wrapR]),i.texParameteri(R,i.TEXTURE_MAG_FILTER,Bt[z]),i.texParameteri(R,i.TEXTURE_MIN_FILTER,Bt[ie]),E.compareFunction&&(i.texParameteri(R,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(R,i.TEXTURE_COMPARE_FUNC,Be[E.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(E.magFilter===Pt||E.minFilter!==Oa&&E.minFilter!==Bi||E.type===mn&&e.has("OES_texture_float_linear")===!1)return;if(E.anisotropy>1||n.get(E).__currentAnisotropy){let j=e.get("EXT_texture_filter_anisotropic");i.texParameterf(R,j.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(E.anisotropy,s.getMaxAnisotropy())),n.get(E).__currentAnisotropy=E.anisotropy}}}function vt(R,E){let z=!1;R.__webglInit===void 0&&(R.__webglInit=!0,E.addEventListener("dispose",U),L(E));let ie=E.source,j=f.get(ie);j===void 0&&(j={},f.set(ie,j));let ce=$(E);if(ce!==R.__cacheKey){j[ce]===void 0&&(j[ce]={texture:i.createTexture(),usedTimes:0},o.memory.textures++,z=!0),j[ce].usedTimes++;let fe=j[R.__cacheKey];fe!==void 0&&(j[R.__cacheKey].usedTimes--,fe.usedTimes===0&&G(E)),R.__cacheKey=ce,R.__webglTexture=j[ce].texture}return z}function te(R,E,z){return Math.floor(Math.floor(R/z)/E)}function he(R,E,z,ie){let ce=R.updateRanges;if(ce.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,E.width,E.height,z,ie,E.data);else{ce.sort((Re,P)=>Re.start-P.start);let fe=0;for(let Re=1;Re<ce.length;Re++){let P=ce[fe],Y=ce[Re],se=P.start+P.count,oe=te(Y.start,E.width,4),xe=te(P.start,E.width,4);Y.start<=se+1&&oe===xe&&te(Y.start+Y.count-1,E.width,4)===oe?P.count=Math.max(P.count,Y.start+Y.count-P.start):(++fe,ce[fe]=Y)}ce.length=fe+1;let Z=t.getParameter(i.UNPACK_ROW_LENGTH),J=t.getParameter(i.UNPACK_SKIP_PIXELS),ue=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,E.width);for(let Re=0,P=ce.length;Re<P;Re++){let Y=ce[Re],se=Math.floor(Y.start/4),oe=Math.ceil(Y.count/4),xe=se%E.width,ye=Math.floor(se/E.width),Ve=oe,re=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,xe),t.pixelStorei(i.UNPACK_SKIP_ROWS,ye),t.texSubImage2D(i.TEXTURE_2D,0,xe,ye,Ve,re,z,ie,E.data)}R.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,Z),t.pixelStorei(i.UNPACK_SKIP_PIXELS,J),t.pixelStorei(i.UNPACK_SKIP_ROWS,ue)}}function ae(R,E,z){let ie=i.TEXTURE_2D;(E.isDataArrayTexture||E.isCompressedArrayTexture)&&(ie=i.TEXTURE_2D_ARRAY),E.isData3DTexture&&(ie=i.TEXTURE_3D);let j=vt(R,E),ce=E.source;t.bindTexture(ie,R.__webglTexture,i.TEXTURE0+z);let fe=n.get(ce);if(ce.version!==fe.__version||j===!0){if(t.activeTexture(i.TEXTURE0+z),(typeof ImageBitmap<"u"&&E.image instanceof ImageBitmap)===!1){let re=ct.getPrimaries(ct.workingColorSpace),nt=E.colorSpace===$n?null:ct.getPrimaries(E.colorSpace),Le=E.colorSpace===$n||re===nt?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Le)}t.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment);let J=y(E.image,!1,s.maxTextureSize);J=ze(E,J);let ue=r.convert(E.format,E.colorSpace),Re=r.convert(E.type),P=b(E.internalFormat,ue,Re,E.normalized,E.colorSpace,E.isVideoTexture);lt(ie,E);let Y,se=E.mipmaps,oe=E.isVideoTexture!==!0,xe=fe.__version===void 0||j===!0,ye=ce.dataReady,Ve=w(E,J);if(E.isDepthTexture)P=x(E.format===zi,E.type),xe&&(oe?t.texStorage2D(i.TEXTURE_2D,1,P,J.width,J.height):t.texImage2D(i.TEXTURE_2D,0,P,J.width,J.height,0,ue,Re,null));else if(E.isDataTexture)if(se.length>0){oe&&xe&&t.texStorage2D(i.TEXTURE_2D,Ve,P,se[0].width,se[0].height);for(let re=0,nt=se.length;re<nt;re++)Y=se[re],oe?ye&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,Y.width,Y.height,ue,Re,Y.data):t.texImage2D(i.TEXTURE_2D,re,P,Y.width,Y.height,0,ue,Re,Y.data);E.generateMipmaps=!1}else oe?(xe&&t.texStorage2D(i.TEXTURE_2D,Ve,P,J.width,J.height),ye&&he(E,J,ue,Re)):t.texImage2D(i.TEXTURE_2D,0,P,J.width,J.height,0,ue,Re,J.data);else if(E.isCompressedTexture)if(E.isCompressedArrayTexture){oe&&xe&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Ve,P,se[0].width,se[0].height,J.depth);for(let re=0,nt=se.length;re<nt;re++)if(Y=se[re],E.format!==ti)if(ue!==null)if(oe){if(ye)if(E.layerUpdates.size>0){let Le=Ad(Y.width,Y.height,E.format,E.type);for(let Me of E.layerUpdates){let ot=Y.data.subarray(Me*Le/Y.data.BYTES_PER_ELEMENT,(Me+1)*Le/Y.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,Me,Y.width,Y.height,1,ue,ot)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,0,Y.width,Y.height,J.depth,ue,Y.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,re,P,Y.width,Y.height,J.depth,0,Y.data,0,0);else Ne("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else oe?ye&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,re,0,0,0,Y.width,Y.height,J.depth,ue,Re,Y.data):t.texImage3D(i.TEXTURE_2D_ARRAY,re,P,Y.width,Y.height,J.depth,0,ue,Re,Y.data);E.layerUpdates.size>0&&E.clearLayerUpdates()}else{oe&&xe&&t.texStorage2D(i.TEXTURE_2D,Ve,P,se[0].width,se[0].height);for(let re=0,nt=se.length;re<nt;re++)Y=se[re],E.format!==ti?ue!==null?oe?ye&&t.compressedTexSubImage2D(i.TEXTURE_2D,re,0,0,Y.width,Y.height,ue,Y.data):t.compressedTexImage2D(i.TEXTURE_2D,re,P,Y.width,Y.height,0,Y.data):Ne("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):oe?ye&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,Y.width,Y.height,ue,Re,Y.data):t.texImage2D(i.TEXTURE_2D,re,P,Y.width,Y.height,0,ue,Re,Y.data)}else if(E.isDataArrayTexture)if(oe){if(xe&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Ve,P,J.width,J.height,J.depth),ye)if(E.layerUpdates.size>0){let re=Ad(J.width,J.height,E.format,E.type);for(let nt of E.layerUpdates){let Le=J.data.subarray(nt*re/J.data.BYTES_PER_ELEMENT,(nt+1)*re/J.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,nt,J.width,J.height,1,ue,Re,Le)}E.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,J.width,J.height,J.depth,ue,Re,J.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,P,J.width,J.height,J.depth,0,ue,Re,J.data);else if(E.isData3DTexture)oe?(xe&&t.texStorage3D(i.TEXTURE_3D,Ve,P,J.width,J.height,J.depth),ye&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,J.width,J.height,J.depth,ue,Re,J.data)):t.texImage3D(i.TEXTURE_3D,0,P,J.width,J.height,J.depth,0,ue,Re,J.data);else if(E.isFramebufferTexture){if(xe)if(oe)t.texStorage2D(i.TEXTURE_2D,Ve,P,J.width,J.height);else{let re=J.width,nt=J.height;for(let Le=0;Le<Ve;Le++)t.texImage2D(i.TEXTURE_2D,Le,P,re,nt,0,ue,Re,null),re>>=1,nt>>=1}}else if(E.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let re=i.canvas;if(re.getAttribute("content")!=="drawable"&&re.setAttribute("content","drawable"),J.hasAttribute("drawable")||J.setAttribute("drawable",""),J.parentNode!==re){re.appendChild(J),u.add(E),re.onpaint=ot=>{let jt=ot.changedElements;for(let li of u)jt.includes(li.image)&&(li.needsUpdate=!0)},re.requestPaint();return}let nt;try{nt=re.getElementImageDefaultSize(J)}catch(ot){if(ot.name!=="InvalidStateError")throw ot;re.requestPaint();return}let Le=Math.ceil(nt.width),Me=Math.ceil(nt.height);if(Le===0||Me===0)return;(xe||R.__width!==Le||R.__height!==Me)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Le,Me,0,i.RGBA,i.UNSIGNED_BYTE,null),R.__width=Le,R.__height=Me),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,J,{width:Le,height:Me}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(se.length>0){if(oe&&xe){let re=$e(se[0]);t.texStorage2D(i.TEXTURE_2D,Ve,P,re.width,re.height)}for(let re=0,nt=se.length;re<nt;re++)Y=se[re],oe?ye&&t.texSubImage2D(i.TEXTURE_2D,re,0,0,ue,Re,Y):t.texImage2D(i.TEXTURE_2D,re,P,ue,Re,Y);E.generateMipmaps=!1}else if(oe){if(xe){let re=$e(J);t.texStorage2D(i.TEXTURE_2D,Ve,P,re.width,re.height)}ye&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,ue,Re,J)}else t.texImage2D(i.TEXTURE_2D,0,P,ue,Re,J);T(E)&&E.mipmapsAutoUpdate===!0&&M(ie),fe.__version=ce.version,E.onUpdate&&E.onUpdate(E)}R.__version=E.version}function Ee(R,E,z){if(E.image.length!==6)return;let ie=vt(R,E),j=E.source;t.bindTexture(i.TEXTURE_CUBE_MAP,R.__webglTexture,i.TEXTURE0+z);let ce=n.get(j);if(j.version!==ce.__version||ie===!0){t.activeTexture(i.TEXTURE0+z);let fe=ct.getPrimaries(ct.workingColorSpace),Z=E.colorSpace===$n?null:ct.getPrimaries(E.colorSpace),J=E.colorSpace===$n||fe===Z?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,E.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,E.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,E.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,J);let ue=E.isCompressedTexture||E.image[0].isCompressedTexture,Re=E.image[0]&&E.image[0].isDataTexture,P=[];for(let Me=0;Me<6;Me++)!ue&&!Re?P[Me]=y(E.image[Me],!0,s.maxCubemapSize):P[Me]=Re?E.image[Me].image:E.image[Me],P[Me]=ze(E,P[Me]);let Y=P[0],se=r.convert(E.format,E.colorSpace),oe=r.convert(E.type),xe=b(E.internalFormat,se,oe,E.normalized,E.colorSpace),ye=E.isVideoTexture!==!0,Ve=ce.__version===void 0||ie===!0,re=j.dataReady,nt=w(E,Y);lt(i.TEXTURE_CUBE_MAP,E);let Le;if(E.isDepthTexture){if(xe=x(E.format===zi,E.type),Ve)if(ye)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,xe,Y.width,Y.height);else for(let Me=0;Me<6;Me++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,0,xe,Y.width,Y.height,0,se,oe,null)}else if(ue){ye&&Ve&&t.texStorage2D(i.TEXTURE_CUBE_MAP,nt,xe,Y.width,Y.height);for(let Me=0;Me<6;Me++){Le=P[Me].mipmaps;for(let ot=0;ot<Le.length;ot++){let jt=Le[ot];E.format!==ti?se!==null?ye?re&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot,0,0,jt.width,jt.height,se,jt.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot,xe,jt.width,jt.height,0,jt.data):Ne("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):ye?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot,0,0,jt.width,jt.height,se,oe,jt.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot,xe,jt.width,jt.height,0,se,oe,jt.data)}}}else{if(Le=E.mipmaps,ye&&Ve){Le.length>0&&nt++;let Me=$e(P[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,nt,xe,Me.width,Me.height)}for(let Me=0;Me<6;Me++)if(Re){ye?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,0,0,0,P[Me].width,P[Me].height,se,oe,P[Me].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,0,xe,P[Me].width,P[Me].height,0,se,oe,P[Me].data);for(let ot=0;ot<Le.length;ot++){let li=Le[ot].image[Me].image;ye?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot+1,0,0,li.width,li.height,se,oe,li.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot+1,xe,li.width,li.height,0,se,oe,li.data)}}else{ye?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,0,0,0,se,oe,P[Me]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,0,xe,se,oe,P[Me]);for(let ot=0;ot<Le.length;ot++){let jt=Le[ot];ye?re&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot+1,0,0,se,oe,jt.image[Me]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+Me,ot+1,xe,se,oe,jt.image[Me])}}}T(E)&&E.mipmapsAutoUpdate===!0&&M(i.TEXTURE_CUBE_MAP),ce.__version=j.version,E.onUpdate&&E.onUpdate(E)}R.__version=E.version}function ge(R,E,z,ie,j,ce){let fe=r.convert(z.format,z.colorSpace),Z=r.convert(z.type),J=b(z.internalFormat,fe,Z,z.normalized,z.colorSpace),ue=n.get(E),Re=n.get(z);if(Re.__renderTarget=E,!ue.__hasExternalTextures){let P=Math.max(1,E.width>>ce),Y=Math.max(1,E.height>>ce);j===i.TEXTURE_3D||j===i.TEXTURE_2D_ARRAY?t.texImage3D(j,ce,J,P,Y,E.depth,0,fe,Z,null):t.texImage2D(j,ce,J,P,Y,0,fe,Z,null)}t.bindFramebuffer(i.FRAMEBUFFER,R),le(E)?l.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ie,j,Re.__webglTexture,0,Nt(E)):(j===i.TEXTURE_2D||j>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&j<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ie,j,Re.__webglTexture,ce),t.bindFramebuffer(i.FRAMEBUFFER,null)}function et(R,E,z){if(i.bindRenderbuffer(i.RENDERBUFFER,R),E.depthBuffer){let ie=E.depthTexture,j=ie&&ie.isDepthTexture?ie.type:null,ce=x(E.stencilBuffer,j),fe=E.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;le(E)?l.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,Nt(E),ce,E.width,E.height):z?i.renderbufferStorageMultisample(i.RENDERBUFFER,Nt(E),ce,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,ce,E.width,E.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,fe,i.RENDERBUFFER,R)}else{let ie=E.textures;for(let j=0;j<ie.length;j++){let ce=ie[j],fe=r.convert(ce.format,ce.colorSpace),Z=r.convert(ce.type),J=b(ce.internalFormat,fe,Z,ce.normalized,ce.colorSpace);le(E)?l.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,Nt(E),J,E.width,E.height):z?i.renderbufferStorageMultisample(i.RENDERBUFFER,Nt(E),J,E.width,E.height):i.renderbufferStorage(i.RENDERBUFFER,J,E.width,E.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function De(R,E,z){let ie=E.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,R),!(E.depthTexture&&E.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let j=n.get(E.depthTexture);j.__renderTarget=E;let ce=ie?E.depthTexture.image[0]:E.depthTexture.image;(!j.__webglTexture||ce.width!==E.width||ce.height!==E.height)&&(ce.width=E.width,ce.height=E.height,E.depthTexture.needsUpdate=!0),ie?_e(E.depthTexture,0):ve(E.depthTexture,0);let fe=j.__webglTexture,Z=Nt(E),J=ie?i.TEXTURE_CUBE_MAP_POSITIVE_X+z:i.TEXTURE_2D,ue=E.depthTexture.format===zi?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(E.depthTexture.format===Ci)le(E)?l.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ue,J,fe,0,Z):i.framebufferTexture2D(i.FRAMEBUFFER,ue,J,fe,0);else if(E.depthTexture.format===zi)le(E)?l.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ue,J,fe,0,Z):i.framebufferTexture2D(i.FRAMEBUFFER,ue,J,fe,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function ut(R){let E=n.get(R),z=R.isWebGLCubeRenderTarget===!0;if(E.__boundDepthTexture!==R.depthTexture){let ie=R.depthTexture;if(E.__depthDisposeCallback&&E.__depthDisposeCallback(),ie){let j=()=>{delete E.__boundDepthTexture,delete E.__depthDisposeCallback,ie.removeEventListener("dispose",j)};ie.addEventListener("dispose",j),E.__depthDisposeCallback=j}E.__boundDepthTexture=ie}if(R.depthTexture&&!E.__autoAllocateDepthBuffer)if(z)for(let ie=0;ie<6;ie++)De(E.__webglFramebuffer[ie],R,ie);else R.texture.mipmaps.length>0?De(E.__webglFramebuffer[0],R,0):De(E.__webglFramebuffer,R,0);else if(z){E.__webglDepthbuffer=[];for(let ie=0;ie<6;ie++)if(t.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer[ie]),E.__webglDepthbuffer[ie]===void 0)E.__webglDepthbuffer[ie]=i.createRenderbuffer(),et(E.__webglDepthbuffer[ie],R,!1);else{let j=R.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ce=E.__webglDepthbuffer[ie];i.bindRenderbuffer(i.RENDERBUFFER,ce),i.framebufferRenderbuffer(i.FRAMEBUFFER,j,i.RENDERBUFFER,ce)}}else if(R.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,E.__webglFramebuffer),E.__webglDepthbuffer===void 0)E.__webglDepthbuffer=i.createRenderbuffer(),et(E.__webglDepthbuffer,R,!1);else{let j=R.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ce=E.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,ce),i.framebufferRenderbuffer(i.FRAMEBUFFER,j,i.RENDERBUFFER,ce)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function gt(R,E,z){let ie=n.get(R);E!==void 0&&ge(ie.__webglFramebuffer,R,R.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),z!==void 0&&ut(R)}function St(R){let E=R.texture,z=n.get(R),ie=n.get(E);R.addEventListener("dispose",I),L(R);let j=R.textures,ce=R.isWebGLCubeRenderTarget===!0,fe=j.length>1;if(fe||(ie.__webglTexture===void 0&&(ie.__webglTexture=i.createTexture()),ie.__version=E.version,o.memory.textures++),ce){z.__webglFramebuffer=[];for(let Z=0;Z<6;Z++)if(E.mipmaps.length>0){z.__webglFramebuffer[Z]=[];for(let J=0;J<E.mipmaps.length;J++)z.__webglFramebuffer[Z][J]=i.createFramebuffer()}else z.__webglFramebuffer[Z]=i.createFramebuffer()}else{if(E.mipmaps.length>0){z.__webglFramebuffer=[];for(let Z=0;Z<E.mipmaps.length;Z++)z.__webglFramebuffer[Z]=i.createFramebuffer()}else z.__webglFramebuffer=i.createFramebuffer();if(fe)for(let Z=0,J=j.length;Z<J;Z++){let ue=n.get(j[Z]);ue.__webglTexture===void 0&&(ue.__webglTexture=i.createTexture(),o.memory.textures++)}if(R.samples>0&&le(R)===!1){z.__webglMultisampledFramebuffer=i.createFramebuffer(),z.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,z.__webglMultisampledFramebuffer);for(let Z=0;Z<j.length;Z++){let J=j[Z];z.__webglColorRenderbuffer[Z]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,z.__webglColorRenderbuffer[Z]);let ue=r.convert(J.format,J.colorSpace),Re=r.convert(J.type),P=b(J.internalFormat,ue,Re,J.normalized,J.colorSpace,R.isXRRenderTarget===!0),Y=Nt(R);i.renderbufferStorageMultisample(i.RENDERBUFFER,Y,P,R.width,R.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Z,i.RENDERBUFFER,z.__webglColorRenderbuffer[Z])}i.bindRenderbuffer(i.RENDERBUFFER,null),R.depthBuffer&&(z.__webglDepthRenderbuffer=i.createRenderbuffer(),et(z.__webglDepthRenderbuffer,R,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(ce){t.bindTexture(i.TEXTURE_CUBE_MAP,ie.__webglTexture),lt(i.TEXTURE_CUBE_MAP,E);for(let Z=0;Z<6;Z++)if(E.mipmaps.length>0)for(let J=0;J<E.mipmaps.length;J++)ge(z.__webglFramebuffer[Z][J],R,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Z,J);else ge(z.__webglFramebuffer[Z],R,E,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Z,0);T(E)?M(i.TEXTURE_CUBE_MAP):E.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,E.mipmaps.length-1),t.unbindTexture()}else if(fe){for(let Z=0,J=j.length;Z<J;Z++){let ue=j[Z],Re=n.get(ue),P=i.TEXTURE_2D;(R.isWebGL3DRenderTarget||R.isWebGLArrayRenderTarget)&&(P=R.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(P,Re.__webglTexture),lt(P,ue),ge(z.__webglFramebuffer,R,ue,i.COLOR_ATTACHMENT0+Z,P,0),T(ue)&&M(P)}t.unbindTexture()}else{let Z=i.TEXTURE_2D;if((R.isWebGL3DRenderTarget||R.isWebGLArrayRenderTarget)&&(Z=R.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(Z,ie.__webglTexture),lt(Z,E),E.mipmaps.length>0)for(let J=0;J<E.mipmaps.length;J++)ge(z.__webglFramebuffer[J],R,E,i.COLOR_ATTACHMENT0,Z,J);else ge(z.__webglFramebuffer,R,E,i.COLOR_ATTACHMENT0,Z,0);T(E)?M(Z):E.mipmaps.length>0&&i.texParameteri(Z,i.TEXTURE_MAX_LEVEL,E.mipmaps.length-1),t.unbindTexture()}R.depthBuffer&&ut(R)}function F(R){let E=R.textures;for(let z=0,ie=E.length;z<ie;z++){let j=E[z];if(T(j)&&j.mipmapsAutoUpdate===!0){let ce=S(R),fe=n.get(j).__webglTexture;t.bindTexture(ce,fe),M(ce),t.unbindTexture()}}}let Jt=[];function dt(R){if(R.samples>0){if(le(R)===!1){let E=R.textures,z=R.width,ie=R.height,j=i.COLOR_BUFFER_BIT,ce=R.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,fe=n.get(R),Z=E.length>1;if(Z)for(let ue=0;ue<E.length;ue++)t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ue,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ue,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,fe.__webglMultisampledFramebuffer),R.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,fe.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,fe.__webglFramebuffer);for(let ue=0;ue<E.length;ue++){if(R.resolveDepthBuffer&&(R.depthBuffer&&(j|=i.DEPTH_BUFFER_BIT),R.stencilBuffer&&R.resolveStencilBuffer&&(j|=i.STENCIL_BUFFER_BIT)),Z){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,fe.__webglColorRenderbuffer[ue]);let Re=n.get(E[ue]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Re,0)}i.blitFramebuffer(0,0,z,ie,0,0,z,ie,j,i.NEAREST),a===!0&&(Jt.length=0,Jt.push(i.COLOR_ATTACHMENT0+ue),R.depthBuffer&&R.storeMultisampledDepthBuffer===!1&&Jt.push(ce),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Jt))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),Z)for(let ue=0;ue<E.length;ue++){t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ue,i.RENDERBUFFER,fe.__webglColorRenderbuffer[ue]);let Re=n.get(E[ue]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,fe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ue,i.TEXTURE_2D,Re,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,fe.__webglMultisampledFramebuffer)}else if(R.depthBuffer&&R.storeMultisampledDepthBuffer===!1&&a){let E=R.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[E])}}}function Nt(R){return Math.min(s.maxSamples,R.samples)}function le(R){let E=n.get(R);return R.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&E.__useRenderToTexture!==!1}function Xt(R){let E=o.render.frame;h.get(R)!==E&&(h.set(R,E),R.update())}function ze(R,E){let z=R.colorSpace,ie=R.format,j=R.type;return R.isCompressedTexture===!0||R.isVideoTexture===!0||z!==fn&&z!==$n&&(ct.getTransfer(z)===At?(ie!==ti||j!==Bn)&&Ne("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):He("WebGLTextures: Unsupported texture color space:",z)),E}function $e(R){return typeof HTMLImageElement<"u"&&R instanceof HTMLImageElement?(c.width=R.naturalWidth||R.width,c.height=R.naturalHeight||R.height):typeof VideoFrame<"u"&&R instanceof VideoFrame?(c.width=R.displayWidth,c.height=R.displayHeight):(c.width=R.width,c.height=R.height),c}this.allocateTextureUnit=je,this.resetTextureUnits=ee,this.getTextureUnits=de,this.setTextureUnits=Te,this.setTexture2D=ve,this.setTexture2DArray=Ae,this.setTexture3D=Fe,this.setTextureCube=_e,this.rebindTextures=gt,this.setupRenderTarget=St,this.updateRenderTargetMipmap=F,this.updateMultisampleRenderTarget=dt,this.setupDepthRenderbuffer=ut,this.setupFrameBufferTexture=ge,this.useMultisampledRTT=le,this.dispose=B}function fS(i,e){function t(n,s=$n){let r,o=ct.getTransfer(s);if(n===Bn)return i.UNSIGNED_BYTE;if(n===Cc)return i.UNSIGNED_SHORT_4_4_4_4;if(n===Ic)return i.UNSIGNED_SHORT_5_5_5_1;if(n===hd)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===ud)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===ld)return i.BYTE;if(n===cd)return i.SHORT;if(n===co)return i.UNSIGNED_SHORT;if(n===Rc)return i.INT;if(n===gi)return i.UNSIGNED_INT;if(n===mn)return i.FLOAT;if(n===Kn)return i.HALF_FLOAT;if(n===dd)return i.ALPHA;if(n===fd)return i.RGB;if(n===ti)return i.RGBA;if(n===Ci)return i.DEPTH_COMPONENT;if(n===zi)return i.DEPTH_STENCIL;if(n===ho)return i.RED;if(n===Pc)return i.RED_INTEGER;if(n===Es)return i.RG;if(n===Lc)return i.RG_INTEGER;if(n===Nc)return i.RGBA_INTEGER;if(n===Fa||n===ka||n===Ba||n===za)if(o===At)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===Fa)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===ka)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===Ba)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===za)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===Fa)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===ka)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===Ba)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===za)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Dc||n===Uc||n===Oc||n===Fc)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Dc)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===Uc)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Oc)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Fc)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===kc||n===Bc||n===zc||n===Hc||n===Gc||n===Ha||n===Vc)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===kc||n===Bc)return o===At?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===zc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===Hc)return r.COMPRESSED_R11_EAC;if(n===Gc)return r.COMPRESSED_SIGNED_R11_EAC;if(n===Ha)return r.COMPRESSED_RG11_EAC;if(n===Vc)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===Wc||n===Xc||n===qc||n===Yc||n===Kc||n===$c||n===Zc||n===Jc||n===jc||n===Qc||n===eh||n===th||n===nh||n===ih)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===Wc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Xc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===qc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===Yc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===Kc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===$c)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===Zc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===Jc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===jc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===Qc)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===eh)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===th)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===nh)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===ih)return o===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===sh||n===rh||n===oh)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===sh)return o===At?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===rh)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===oh)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===ah||n===lh||n===Ga||n===ch)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===ah)return r.COMPRESSED_RED_RGTC1_EXT;if(n===lh)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===Ga)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===ch)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===lr?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:t}}var pS=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,mS=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,Fd=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new ca(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new Yn({vertexShader:pS,fragmentShader:mS,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new tt(new On(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},kd=class extends Ii{constructor(e,t){super();let n=this,s=null,r=1,o=null,l="local-floor",a=1,c=null,h=null,u=null,d=null,f=null,p=null,_=typeof XRWebGLBinding<"u",m=new Fd,g={},y=t.getContextAttributes(),T=null,M=null,S=[],b=[],x=new ne,w=null,L=null,C=new en;C.viewport=new st;let U=new en;U.viewport=new st;let I=[C,U],D=new Ec,k=null,B=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function($){let ve=S[$];return ve===void 0&&(ve=new Wr,S[$]=ve),ve.getTargetRaySpace()},this.getControllerGrip=function($){let ve=S[$];return ve===void 0&&(ve=new Wr,S[$]=ve),ve.getGripSpace()},this.getHand=function($){let ve=S[$];return ve===void 0&&(ve=new Wr,S[$]=ve),ve.getHandSpace()};function K($){let ve=b.indexOf($.inputSource);if(ve===-1)return;let Ae=S[ve];Ae!==void 0&&(Ae.update($.inputSource,$.frame,c||o),Ae.dispatchEvent({type:$.type,data:$.inputSource}))}function G(){s.removeEventListener("select",K),s.removeEventListener("selectstart",K),s.removeEventListener("selectend",K),s.removeEventListener("squeeze",K),s.removeEventListener("squeezestart",K),s.removeEventListener("squeezeend",K),s.removeEventListener("end",G),s.removeEventListener("inputsourceschange",Q);for(let $=0;$<S.length;$++){let ve=b[$];ve!==null&&(b[$]=null,S[$].disconnect(ve))}k=null,B=null,m.reset();for(let $ in g)delete g[$];if(e.setRenderTarget(T),f=null,d=null,u=null,s=null,M=null,je.stop(),n.isPresenting=!1,e.setPixelRatio(w),e.setSize(x.width,x.height,!1),L!==null){let $=L.camera;$.fov=L.fov,$.zoom=L.zoom,$.updateProjectionMatrix(),L=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function($){r=$,n.isPresenting===!0&&Ne("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function($){l=$,n.isPresenting===!0&&Ne("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return c||o},this.setReferenceSpace=function($){c=$},this.getBaseLayer=function(){return d!==null?d:f},this.getBinding=function(){return u===null&&_&&(u=new XRWebGLBinding(s,t)),u},this.getFrame=function(){return p},this.getSession=function(){return s},this.setSession=async function($){if(s=$,s!==null){if(T=e.getRenderTarget(),s.addEventListener("select",K),s.addEventListener("selectstart",K),s.addEventListener("selectend",K),s.addEventListener("squeeze",K),s.addEventListener("squeezestart",K),s.addEventListener("squeezeend",K),s.addEventListener("end",G),s.addEventListener("inputsourceschange",Q),y.xrCompatible!==!0&&await t.makeXRCompatible(),w=e.getPixelRatio(),e.getSize(x),_&&"createProjectionLayer"in XRWebGLBinding.prototype){let Ae=null,Fe=null,_e=null;y.depth&&(_e=y.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,Ae=y.stencil?zi:Ci,Fe=y.stencil?lr:gi);let ke={colorFormat:t.RGBA8,depthFormat:_e,scaleFactor:r};u=this.getBinding(),d=u.createProjectionLayer(ke),s.updateRenderState({layers:[d]}),e.setPixelRatio(1),e.setSize(d.textureWidth,d.textureHeight,!1),M=new bn(d.textureWidth,d.textureHeight,{format:ti,type:Bn,depthTexture:new mi(d.textureWidth,d.textureHeight,Fe,void 0,void 0,void 0,void 0,void 0,void 0,Ae),stencilBuffer:y.stencil,colorSpace:e.outputColorSpace,samples:y.antialias?4:0,resolveDepthBuffer:d.ignoreDepthValues===!1,resolveStencilBuffer:d.ignoreDepthValues===!1,storeMultisampledDepthBuffer:d.ignoreDepthValues===!1,storeMultisampledStencilBuffer:d.ignoreDepthValues===!1})}else{let Ae={antialias:y.antialias,alpha:!0,depth:y.depth,stencil:y.stencil,framebufferScaleFactor:r};f=new XRWebGLLayer(s,t,Ae),s.updateRenderState({baseLayer:f}),e.setPixelRatio(1),e.setSize(f.framebufferWidth,f.framebufferHeight,!1),M=new bn(f.framebufferWidth,f.framebufferHeight,{format:ti,type:Bn,colorSpace:e.outputColorSpace,stencilBuffer:y.stencil,resolveDepthBuffer:f.ignoreDepthValues===!1,resolveStencilBuffer:f.ignoreDepthValues===!1,storeMultisampledDepthBuffer:f.ignoreDepthValues===!1,storeMultisampledStencilBuffer:f.ignoreDepthValues===!1})}M.isXRRenderTarget=!0,this.setFoveation(a),c=null,o=await s.requestReferenceSpace(l),je.setContext(s),je.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return m.getDepthTexture()};function Q($){for(let ve=0;ve<$.removed.length;ve++){let Ae=$.removed[ve],Fe=b.indexOf(Ae);Fe>=0&&(b[Fe]=null,S[Fe].disconnect(Ae))}for(let ve=0;ve<$.added.length;ve++){let Ae=$.added[ve],Fe=b.indexOf(Ae);if(Fe===-1){for(let ke=0;ke<S.length;ke++)if(ke>=b.length){b.push(Ae),Fe=ke;break}else if(b[ke]===null){b[ke]=Ae,Fe=ke;break}if(Fe===-1)break}let _e=S[Fe];_e&&_e.connect(Ae)}}function X($,ve){ve===null?$.matrixWorld.copy($.matrix):$.matrixWorld.multiplyMatrices(ve.matrixWorld,$.matrix),$.matrixWorldInverse.copy($.matrixWorld).invert()}this.updateCamera=function($){if(s===null)return;let ve=$.near,Ae=$.far;m.texture!==null&&(m.depthNear>0&&(ve=m.depthNear),m.depthFar>0&&(Ae=m.depthFar)),D.near=U.near=C.near=ve,D.far=U.far=C.far=Ae,(k!==D.near||B!==D.far)&&(s.updateRenderState({depthNear:D.near,depthFar:D.far}),k=D.near,B=D.far),D.layers.mask=$.layers.mask|6,C.layers.mask=D.layers.mask&-5,U.layers.mask=D.layers.mask&-3;let Fe=$.parent,_e=D.cameras;X(D,Fe);for(let ke=0;ke<_e.length;ke++)X(_e[ke],Fe);D.projectionMatrix.copy(C.projectionMatrix),D.projectionMatrixInverse.copy(C.projectionMatrixInverse),L===null&&$.isPerspectiveCamera&&(L={camera:$,fov:$.fov,zoom:$.zoom}),ee($,D,Fe)};function ee($,ve,Ae){Ae===null?$.matrix.copy(ve.matrixWorld):($.matrix.copy(Ae.matrixWorld),$.matrix.invert(),$.matrix.multiply(ve.matrixWorld)),$.matrix.decompose($.position,$.quaternion,$.scale),$.updateMatrixWorld(!0),$.projectionMatrix.copy(ve.projectionMatrix),$.projectionMatrixInverse.copy(ve.projectionMatrixInverse),$.isPerspectiveCamera&&($.fov=qs*2*Math.atan(1/$.projectionMatrix.elements[5]),$.zoom=1)}this.getCamera=function(){return D},this.getFoveation=function(){if(!(d===null&&f===null))return a},this.setFoveation=function($){a=$,d!==null&&(d.fixedFoveation=$),f!==null&&f.fixedFoveation!==void 0&&(f.fixedFoveation=$)},this.hasDepthSensing=function(){return m.texture!==null},this.getDepthSensingMesh=function(){return m.getMesh(D)},this.getCameraTexture=function($){return g[$]};let de=null;function Te($,ve){if(h=ve.getViewerPose(c||o),p=ve,h!==null){let Ae=h.views;f!==null&&(e.setRenderTargetFramebuffer(M,f.framebuffer),e.setRenderTarget(M));let Fe=!1;Ae.length!==D.cameras.length&&(D.cameras.length=0,Fe=!0);for(let Be=0;Be<Ae.length;Be++){let lt=Ae[Be],vt=null;if(f!==null)vt=f.getViewport(lt);else{let he=u.getViewSubImage(d,lt);vt=he.viewport,Be===0&&(e.setRenderTargetTextures(M,he.colorTexture,he.depthStencilTexture),e.setRenderTarget(M))}let te=I[Be];te===void 0&&(te=new en,te.layers.enable(Be),te.viewport=new st,I[Be]=te),te.matrix.fromArray(lt.transform.matrix),te.matrix.decompose(te.position,te.quaternion,te.scale),te.projectionMatrix.fromArray(lt.projectionMatrix),te.projectionMatrixInverse.copy(te.projectionMatrix).invert(),te.viewport.set(vt.x,vt.y,vt.width,vt.height),Be===0&&(D.matrix.copy(te.matrix),D.matrix.decompose(D.position,D.quaternion,D.scale)),Fe===!0&&D.cameras.push(te)}let _e=s.enabledFeatures;if(_e&&_e.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&_){u=n.getBinding();let Be=u.getDepthInformation(Ae[0]);Be&&Be.isValid&&Be.texture&&m.init(Be,s.renderState)}if(_e&&_e.includes("camera-access")&&_){e.state.unbindTexture(),u=n.getBinding();for(let Be=0;Be<Ae.length;Be++){let lt=Ae[Be].camera;if(lt){let vt=g[lt];vt||(vt=new ca,g[lt]=vt);let te=u.getCameraImage(lt);vt.sourceTexture=te}}}}for(let Ae=0;Ae<S.length;Ae++){let Fe=b[Ae],_e=S[Ae];Fe!==null&&_e!==void 0&&_e.update(Fe,ve,c||o)}de&&de($,ve),ve.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ve}),p=null}let je=new Wg;je.setAnimationLoop(Te),this.setAnimationLoop=function($){de=$},this.dispose=function(){}}},gS=new Ge,e0=new Je;e0.set(-1,0,0,0,1,0,0,0,1);function xS(i,e){function t(m,g){m.matrixAutoUpdate===!0&&m.updateMatrix(),g.value.copy(m.matrix)}function n(m,g){g.color.getRGB(m.fogColor.value,wd(i)),g.isFog?(m.fogNear.value=g.near,m.fogFar.value=g.far):g.isFogExp2&&(m.fogDensity.value=g.density)}function s(m,g,y,T,M){g.isNodeMaterial?g.uniformsNeedUpdate=!1:g.isMeshBasicMaterial?r(m,g):g.isMeshLambertMaterial?(r(m,g),g.envMap&&(m.envMapIntensity.value=g.envMapIntensity)):g.isMeshToonMaterial?(r(m,g),u(m,g)):g.isMeshPhongMaterial?(r(m,g),h(m,g),g.envMap&&(m.envMapIntensity.value=g.envMapIntensity)):g.isMeshStandardMaterial?(r(m,g),d(m,g),g.isMeshPhysicalMaterial&&f(m,g,M)):g.isMeshMatcapMaterial?(r(m,g),p(m,g)):g.isMeshDepthMaterial?r(m,g):g.isMeshDistanceMaterial?(r(m,g),_(m,g)):g.isMeshNormalMaterial?r(m,g):g.isLineBasicMaterial?(o(m,g),g.isLineDashedMaterial&&l(m,g)):g.isPointsMaterial?a(m,g,y,T):g.isSpriteMaterial?c(m,g):g.isShadowMaterial?(m.color.value.copy(g.color),m.opacity.value=g.opacity):g.isShaderMaterial&&(g.uniformsNeedUpdate=!1)}function r(m,g){m.opacity.value=g.opacity,g.color&&m.diffuse.value.copy(g.color),g.emissive&&m.emissive.value.copy(g.emissive).multiplyScalar(g.emissiveIntensity),g.map&&(m.map.value=g.map,t(g.map,m.mapTransform)),g.alphaMap&&(m.alphaMap.value=g.alphaMap,t(g.alphaMap,m.alphaMapTransform)),g.bumpMap&&(m.bumpMap.value=g.bumpMap,t(g.bumpMap,m.bumpMapTransform),m.bumpScale.value=g.bumpScale,g.side===pn&&(m.bumpScale.value*=-1)),g.normalMap&&(m.normalMap.value=g.normalMap,t(g.normalMap,m.normalMapTransform),m.normalScale.value.copy(g.normalScale),g.side===pn&&m.normalScale.value.negate()),g.displacementMap&&(m.displacementMap.value=g.displacementMap,t(g.displacementMap,m.displacementMapTransform),m.displacementScale.value=g.displacementScale,m.displacementBias.value=g.displacementBias),g.emissiveMap&&(m.emissiveMap.value=g.emissiveMap,t(g.emissiveMap,m.emissiveMapTransform)),g.specularMap&&(m.specularMap.value=g.specularMap,t(g.specularMap,m.specularMapTransform)),g.alphaTest>0&&(m.alphaTest.value=g.alphaTest);let y=e.get(g),T=y.envMap,M=y.envMapRotation;T&&(m.envMap.value=T,m.envMapRotation.value.setFromMatrix4(gS.makeRotationFromEuler(M)).transpose(),T.isCubeTexture&&T.isRenderTargetTexture===!1&&m.envMapRotation.value.premultiply(e0),m.reflectivity.value=g.reflectivity,m.ior.value=g.ior,m.refractionRatio.value=g.refractionRatio),g.lightMap&&(m.lightMap.value=g.lightMap,m.lightMapIntensity.value=g.lightMapIntensity,t(g.lightMap,m.lightMapTransform)),g.aoMap&&(m.aoMap.value=g.aoMap,m.aoMapIntensity.value=g.aoMapIntensity,t(g.aoMap,m.aoMapTransform))}function o(m,g){m.diffuse.value.copy(g.color),m.opacity.value=g.opacity,g.map&&(m.map.value=g.map,t(g.map,m.mapTransform))}function l(m,g){m.dashSize.value=g.dashSize,m.totalSize.value=g.dashSize+g.gapSize,m.scale.value=g.scale}function a(m,g,y,T){m.diffuse.value.copy(g.color),m.opacity.value=g.opacity,m.size.value=g.size*y,m.scale.value=T*.5,g.map&&(m.map.value=g.map,t(g.map,m.uvTransform)),g.alphaMap&&(m.alphaMap.value=g.alphaMap,t(g.alphaMap,m.alphaMapTransform)),g.alphaTest>0&&(m.alphaTest.value=g.alphaTest)}function c(m,g){m.diffuse.value.copy(g.color),m.opacity.value=g.opacity,m.rotation.value=g.rotation,g.map&&(m.map.value=g.map,t(g.map,m.mapTransform)),g.alphaMap&&(m.alphaMap.value=g.alphaMap,t(g.alphaMap,m.alphaMapTransform)),g.alphaTest>0&&(m.alphaTest.value=g.alphaTest)}function h(m,g){m.specular.value.copy(g.specular),m.shininess.value=Math.max(g.shininess,1e-4)}function u(m,g){g.gradientMap&&(m.gradientMap.value=g.gradientMap)}function d(m,g){m.metalness.value=g.metalness,g.metalnessMap&&(m.metalnessMap.value=g.metalnessMap,t(g.metalnessMap,m.metalnessMapTransform)),m.roughness.value=g.roughness,g.roughnessMap&&(m.roughnessMap.value=g.roughnessMap,t(g.roughnessMap,m.roughnessMapTransform)),g.envMap&&(m.envMapIntensity.value=g.envMapIntensity)}function f(m,g,y){m.ior.value=g.ior,g.diffuseRoughness>0&&(m.diffuseRoughness.value=g.diffuseRoughness,g.diffuseRoughnessMap&&(m.diffuseRoughnessMap.value=g.diffuseRoughnessMap,t(g.diffuseRoughnessMap,m.diffuseRoughnessMapTransform))),g.sheen>0&&(m.sheenColor.value.copy(g.sheenColor).multiplyScalar(g.sheen),m.sheenRoughness.value=g.sheenRoughness,g.sheenColorMap&&(m.sheenColorMap.value=g.sheenColorMap,t(g.sheenColorMap,m.sheenColorMapTransform)),g.sheenRoughnessMap&&(m.sheenRoughnessMap.value=g.sheenRoughnessMap,t(g.sheenRoughnessMap,m.sheenRoughnessMapTransform))),g.clearcoat>0&&(m.clearcoat.value=g.clearcoat,m.clearcoatRoughness.value=g.clearcoatRoughness,g.clearcoatMap&&(m.clearcoatMap.value=g.clearcoatMap,t(g.clearcoatMap,m.clearcoatMapTransform)),g.clearcoatRoughnessMap&&(m.clearcoatRoughnessMap.value=g.clearcoatRoughnessMap,t(g.clearcoatRoughnessMap,m.clearcoatRoughnessMapTransform)),g.clearcoatNormalMap&&(m.clearcoatNormalMap.value=g.clearcoatNormalMap,t(g.clearcoatNormalMap,m.clearcoatNormalMapTransform),m.clearcoatNormalScale.value.copy(g.clearcoatNormalScale),g.side===pn&&m.clearcoatNormalScale.value.negate())),g.dispersion>0&&(m.dispersion.value=g.dispersion),g.retroreflectivity>0&&(m.retroreflectivity.value=g.retroreflectivity),g.iridescence>0&&(m.iridescence.value=g.iridescence,m.iridescenceIOR.value=g.iridescenceIOR,m.iridescenceThicknessMinimum.value=g.iridescenceThicknessMinimum,m.iridescenceThicknessMaximum.value=g.iridescenceThicknessMaximum,g.iridescenceMap&&(m.iridescenceMap.value=g.iridescenceMap,t(g.iridescenceMap,m.iridescenceMapTransform)),g.iridescenceThicknessMap&&(m.iridescenceThicknessMap.value=g.iridescenceThicknessMap,t(g.iridescenceThicknessMap,m.iridescenceThicknessMapTransform))),g.transmission>0&&(m.transmission.value=g.transmission,m.transmissionSamplerMap.value=y.texture,m.transmissionSamplerSize.value.set(y.width,y.height),g.transmissionMap&&(m.transmissionMap.value=g.transmissionMap,t(g.transmissionMap,m.transmissionMapTransform)),m.thickness.value=g.thickness,g.thicknessMap&&(m.thicknessMap.value=g.thicknessMap,t(g.thicknessMap,m.thicknessMapTransform)),m.attenuationDistance.value=g.attenuationDistance,m.attenuationColor.value.copy(g.attenuationColor)),g.anisotropy>0&&(m.anisotropyVector.value.set(g.anisotropy*Math.cos(g.anisotropyRotation),g.anisotropy*Math.sin(g.anisotropyRotation)),g.anisotropyMap&&(m.anisotropyMap.value=g.anisotropyMap,t(g.anisotropyMap,m.anisotropyMapTransform))),m.specularIntensity.value=g.specularIntensity,m.specularColor.value.copy(g.specularColor),g.specularColorMap&&(m.specularColorMap.value=g.specularColorMap,t(g.specularColorMap,m.specularColorMapTransform)),g.specularIntensityMap&&(m.specularIntensityMap.value=g.specularIntensityMap,t(g.specularIntensityMap,m.specularIntensityMapTransform))}function p(m,g){g.matcap&&(m.matcap.value=g.matcap)}function _(m,g){let y=e.get(g).light;m.referencePosition.value.setFromMatrixPosition(y.matrixWorld),m.nearDistance.value=y.shadow.camera.near,m.farDistance.value=y.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function vS(i,e,t,n){let s={},r={};function o(y,T){let M=T.program;n.uniformBlockBinding(y,M,s[y.id])}function l(y,T){let M=s[y.id];M===void 0&&(p(y),M=a(y),s[y.id]=M,y.addEventListener("dispose",m));let S=T.program;n.updateUBOMapping(y,S);let b=e.render.frame;r[y.id]!==b&&(c(y),r[y.id]=b)}function a(y){let T=i.createBuffer(),M=y.__size,S=y.usage;return i.bindBuffer(i.UNIFORM_BUFFER,T),i.bufferData(i.UNIFORM_BUFFER,M,S),i.bindBuffer(i.UNIFORM_BUFFER,null),T}function c(y){let T=s[y.id],M=y.uniforms,S=y.__cache;i.bindBuffer(i.UNIFORM_BUFFER,T);for(let b=0,x=M.length;b<x;b++){let w=M[b];if(Array.isArray(w))for(let L=0,C=w.length;L<C;L++)h(w[L],b,L,S);else h(w,b,0,S)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function h(y,T,M,S){if(d(y,T,M,S)===!0){let b=y.__offset,x=y.value;if(Array.isArray(x)){let w=0;for(let L=0;L<x.length;L++){let C=x[L],U=_(C,!0);u(C,y.__data,w),w+=U.storage/Float32Array.BYTES_PER_ELEMENT}}else u(x,y.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,b,y.__data)}}function u(y,T,M){typeof y=="number"||typeof y=="boolean"?T[M]=y:y.isMatrix3?(T[M]=y.elements[0],T[M+1]=y.elements[1],T[M+2]=y.elements[2],T[M+3]=0,T[M+4]=y.elements[3],T[M+5]=y.elements[4],T[M+6]=y.elements[5],T[M+7]=0,T[M+8]=y.elements[6],T[M+9]=y.elements[7],T[M+10]=y.elements[8],T[M+11]=0):ArrayBuffer.isView(y)?T.set(y.subarray(0,T.length-M),M):y.toArray(T,M)}function d(y,T,M,S){let b=y.value,x=T+"_"+M;if(Array.isArray(b)){S[x]===void 0&&(S[x]=[]);let w=S[x],L=!1;for(let C=0;C<b.length;C++)f(b[C],w,C)===!0&&(L=!0);return L}return f(b,S,x)}function f(y,T,M){if(T[M]===void 0)return typeof y=="number"||typeof y=="boolean"?T[M]=y:ArrayBuffer.isView(y)?T[M]=y.slice():T[M]=y.clone(),!0;{let S=T[M];if(typeof y=="number"||typeof y=="boolean"){if(S!==y)return T[M]=y,!0}else{if(ArrayBuffer.isView(y))return!0;if(S.equals(y)===!1)return S.copy(y),!0}}return!1}function p(y){let T=y.uniforms,M=0,S=16;for(let x=0,w=T.length;x<w;x++){let L=Array.isArray(T[x])?T[x]:[T[x]];for(let C=0,U=L.length;C<U;C++){let I=L[C],D=Array.isArray(I.value)?I.value:[I.value],k=Array.isArray(T[x])||Array.isArray(I.value),B=M;for(let G=0,Q=D.length;G<Q;G++){let X=D[G],ee=_(X,k),de=M%S,Te=de%ee.boundary,je=de+Te;M+=Te,je!==0&&S-je<ee.storage&&(M+=S-je),G===0&&(B=M),M+=ee.storage}let K=I.type==="int"?Int32Array:I.type==="uint"?Uint32Array:Float32Array;I.__data=new K((M-B)/Float32Array.BYTES_PER_ELEMENT),I.__offset=B}}let b=M%S;return b>0&&(M+=S-b),y.__size=M,y.__cache={},this}function _(y,T){let M={boundary:0,storage:0};return typeof y=="number"||typeof y=="boolean"?(M.boundary=4,M.storage=4):y.isVector2?(M.boundary=8,M.storage=8):y.isVector3||y.isColor?(M.boundary=16,M.storage=12):y.isVector4?(M.boundary=16,M.storage=16):y.isMatrix3?(M.boundary=16,M.storage=48):y.isMatrix4?(M.boundary=16,M.storage=64):y.isTexture?Ne("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(y)?(M.boundary=16,M.storage=y.byteLength):Ne("WebGLRenderer: Unsupported uniform value type.",y),T===!0&&(M.boundary=16,M.storage=Math.ceil(M.storage/16)*16),M}function m(y){let T=y.target;T.removeEventListener("dispose",m),i.deleteBuffer(s[T.id]),delete s[T.id],delete r[T.id]}function g(){for(let y in s)i.deleteBuffer(s[y]);s={},r={}}return{bind:o,update:l,dispose:g}}var _S=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Hi=null;function yS(){return Hi===null&&(Hi=new Kr(_S,16,16,Es,Kn),Hi.name="DFG_LUT",Hi.minFilter=Yt,Hi.magFilter=Yt,Hi.wrapS=jn,Hi.wrapT=jn,Hi.generateMipmaps=!1,Hi.needsUpdate=!0),Hi}var vh=class{constructor(e={}){let{canvas:t=ug(),context:n=null,depth:s=!0,stencil:r=!1,alpha:o=!1,antialias:l=!1,premultipliedAlpha:a=!0,preserveDrawingBuffer:c=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:u=!1,reversedDepthBuffer:d=!1,outputBufferType:f=Bn}=e;this.isWebGLRenderer=!0;let p;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");p=n.getContextAttributes().alpha}else p=o;let _=f,m=new Set([Nc,Lc,Pc]),g=new Set([Bn,gi,co,lr,Cc,Ic]),y=new Uint32Array(4),T=new Int32Array(4),M={textures:[],min:[],max:[],resolution:[],intensity:[]},S=null,b=null,x=[],w=[],L=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=ki,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let C=this,U=!1,I=null,D=null,k=null,B=null;this._outputColorSpace=rn;let K=0,G=0,Q=null,X=-1,ee=null,de=new st,Te=new st,je=null,$=new Oe(0),ve=0,Ae=t.width,Fe=t.height,_e=1,ke=null,Bt=null,Be=new st(0,0,Ae,Fe),lt=new st(0,0,Ae,Fe),vt=!1,te=new Ss,he=new oc,ae=!1,Ee=!1,ge=new Ge,et=new N,De=new st,ut={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},gt=!1;function St(){return Q===null?_e:1}let F=n;function Jt(A,O){return t.getContext(A,O)}let dt,Nt,le,Xt,ze,$e,R,E,z,ie,j,ce,fe,Z,J,ue,Re,P,Y,se,oe,xe,ye;try{let A={alpha:!0,depth:s,stencil:r,antialias:l,premultipliedAlpha:a,preserveDrawingBuffer:c,powerPreference:h,failIfMajorPerformanceCaveat:u};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",nt,!1),t.addEventListener("webglcontextrestored",Le,!1),t.addEventListener("webglcontextcreationerror",Me,!1),F===null){let O="webgl2";if(F=Jt(O,A),F===null)throw Jt(O)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Ve()}catch(A){throw t.removeEventListener("webglcontextlost",nt,!1),t.removeEventListener("webglcontextrestored",Le,!1),t.removeEventListener("webglcontextcreationerror",Me,!1),He("WebGLRenderer: "+A.message),A}function Ve(){dt=new PM(F),dt.init(),oe=new fS(F,dt),Nt=new yM(F,dt,e,oe),le=new uS(F,dt),Nt.reversedDepthBuffer&&d&&le.buffers.depth.setReversed(!0),D=F.createFramebuffer(),k=F.createFramebuffer(),B=F.createFramebuffer(),Xt=new DM(F),ze=new Jb,$e=new dS(F,dt,le,ze,Nt,oe,Xt),R=new IM(C),E=new Nv(F),xe=new vM(F,E),z=new LM(F,E,Xt,xe),ie=new OM(F,z,E,xe,Xt),P=new UM(F,Nt,$e),J=new MM(ze),j=new Zb(C,R,dt,Nt,xe,J),ce=new xS(C,ze),fe=new Qb,Z=new rS(dt),Re=new xM(C,R,le,ie,p,a),ue=new hS(C,ie,Nt),ye=new vS(F,Xt,Nt,le),Y=new _M(F,dt,Xt),se=new NM(F,dt,Xt),Xt.programs=j.programs,C.capabilities=Nt,C.extensions=dt,C.properties=ze,C.renderLists=fe,C.shadowMap=ue,C.state=le,C.info=Xt}_!==Bn&&(L=new kM(_,t.width,t.height,l,s,r));let re=new kd(C,F);this.xr=re,this.getContext=function(){return F},this.getContextAttributes=function(){return F.getContextAttributes()},this.forceContextLoss=function(){let A=dt.get("WEBGL_lose_context");A&&A.loseContext()},this.forceContextRestore=function(){let A=dt.get("WEBGL_lose_context");A&&A.restoreContext()},this.getPixelRatio=function(){return _e},this.setPixelRatio=function(A){A===void 0||A===_e||(_e=A,this.setSize(Ae,Fe,!1))},this.getSize=function(A){return A.set(Ae,Fe)},this.setSize=function(A,O,W=!0){if(re.isPresenting){Ne("WebGLRenderer: Can't change size while VR device is presenting.");return}Ae=A,Fe=O,t.width=Math.floor(A*_e),t.height=Math.floor(O*_e),W===!0&&(t.style.width=A+"px",t.style.height=O+"px"),L!==null&&L.setSize(t.width,t.height),this.setViewport(0,0,A,O)},this.getDrawingBufferSize=function(A){return A.set(Ae*_e,Fe*_e).floor()},this.setDrawingBufferSize=function(A,O,W){Ae=A,Fe=O,_e=W,t.width=Math.floor(A*W),t.height=Math.floor(O*W),L!==null&&L.setSize(t.width,t.height),this.setViewport(0,0,A,O)},this.setEffects=function(A){if(_===Bn){He("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(A){for(let O=0;O<A.length;O++)if(A[O].isOutputPass===!0){Ne("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}L.setEffects(A||[])},this.getCurrentViewport=function(A){return A.copy(de)},this.getViewport=function(A){return A.copy(Be)},this.setViewport=function(A,O,W,H){A.isVector4?Be.set(A.x,A.y,A.z,A.w):Be.set(A,O,W,H),le.viewport(de.copy(Be).multiplyScalar(St()).round())},this.getScissor=function(A){return A.copy(lt)},this.setScissor=function(A,O,W,H){A.isVector4?lt.set(A.x,A.y,A.z,A.w):lt.set(A,O,W,H),le.scissor(Te.copy(lt).multiplyScalar(St()).round())},this.getScissorTest=function(){return vt},this.setScissorTest=function(A){le.setScissorTest(vt=A)},this.setOpaqueSort=function(A){ke=A},this.setTransparentSort=function(A){Bt=A},this.getClearColor=function(A){return A.copy(Re.getClearColor())},this.setClearColor=function(){Re.setClearColor(...arguments)},this.getClearAlpha=function(){return Re.getClearAlpha()},this.setClearAlpha=function(){Re.setClearAlpha(...arguments)},this.clear=function(A=!0,O=!0,W=!0){let H=0;if(A){let V=!1;if(Q!==null){let pe=Q.texture.format;V=m.has(pe)}if(V){let pe=Q.texture.type,Ce=g.has(pe),me=Re.getClearColor(),we=Re.getClearAlpha(),Ue=me.r,Ye=me.g,xt=me.b;Ce?(y[0]=Ue,y[1]=Ye,y[2]=xt,y[3]=we,F.clearBufferuiv(F.COLOR,0,y)):(T[0]=Ue,T[1]=Ye,T[2]=xt,T[3]=we,F.clearBufferiv(F.COLOR,0,T))}else H|=F.COLOR_BUFFER_BIT}O&&(H|=F.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),W&&(H|=F.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),H!==0&&F.clear(H)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(A){A.setRenderer(this),I=A},this.dispose=function(){t.removeEventListener("webglcontextlost",nt,!1),t.removeEventListener("webglcontextrestored",Le,!1),t.removeEventListener("webglcontextcreationerror",Me,!1),L!==null&&L.dispose(),Re.dispose(),fe.dispose(),Z.dispose(),$e.dispose(),ze.dispose(),R.dispose(),ie.dispose(),z.dispose(),xe.dispose(),ye.dispose(),j.dispose(),re.dispose(),re.removeEventListener("sessionstart",Rp),re.removeEventListener("sessionend",Cp),Us.stop()};function nt(A){A.preventDefault(),ea("WebGLRenderer: Context Lost."),U=!0}function Le(){ea("WebGLRenderer: Context Restored."),U=!1;let A=Xt.autoReset,O=ue.enabled,W=ue.autoUpdate,H=ue.needsUpdate,V=ue.type;Ve(),Xt.autoReset=A,ue.enabled=O,ue.autoUpdate=W,ue.needsUpdate=H,ue.type=V}function Me(A){He("WebGLRenderer: A WebGL context could not be created. Reason: ",A.statusMessage)}function ot(A){let O=A.target;O.removeEventListener("dispose",ot),jt(O)}function jt(A){li(A),ze.remove(A)}function li(A){let O=ze.get(A).programs;O!==void 0&&(O.forEach(function(W){j.releaseProgram(W)}),(A.isShaderMaterial||A.isNodeMaterial)&&j.releaseShaderCache(A))}this.renderBufferDirect=function(A,O,W,H,V,pe){O===null&&(O=ut);let Ce=V.isMesh&&V.matrixWorld.determinantAffine()<0,me=Q0(A,O,W,H,V);le.setMaterial(H,Ce);let we=W.index,Ue=1;if(H.wireframe===!0){if(we=z.getWireframeAttribute(W),we===void 0)return;Ue=2}let Ye=W.drawRange,xt=W.attributes.position,Pe=Ye.start*Ue,ft=(Ye.start+Ye.count)*Ue;pe!==null&&(Pe=Math.max(Pe,pe.start*Ue),ft=Math.min(ft,(pe.start+pe.count)*Ue)),we!==null?(Pe=Math.max(Pe,0),ft=Math.min(ft,we.count)):xt!=null&&(Pe=Math.max(Pe,0),ft=Math.min(ft,xt.count));let qt=ft-Pe;if(qt<0||qt===1/0)return;xe.setup(V,H,me,W,we);let Ot,Dt=Y;if(we!==null&&(Ot=E.get(we),Dt=se,Dt.setIndex(Ot)),V.isMesh)H.wireframe===!0?(le.setLineWidth(H.wireframeLinewidth*St()),Dt.setMode(F.LINES)):Dt.setMode(F.TRIANGLES);else if(V.isLine){let vn=H.linewidth;vn===void 0&&(vn=1),le.setLineWidth(vn*St()),V.isLineSegments?Dt.setMode(F.LINES):V.isLineLoop?Dt.setMode(F.LINE_LOOP):Dt.setMode(F.LINE_STRIP)}else V.isPoints?Dt.setMode(F.POINTS):V.isSprite&&Dt.setMode(F.TRIANGLES);if(V.isBatchedMesh)if(dt.get("WEBGL_multi_draw"))Dt.renderMultiDraw(V._multiDrawStarts,V._multiDrawCounts,V._multiDrawCount);else{let vn=V._multiDrawStarts,Ie=V._multiDrawCounts,An=V._multiDrawCount,wt=we?E.get(we).bytesPerElement:1,Os=ze.get(H).currentProgram.getUniforms();for(let _n=0;_n<An;_n++)Os.setValue(F,"_gl_DrawID",_n),Dt.render(vn[_n]/wt,Ie[_n])}else if(V.isInstancedMesh)Dt.renderInstances(Pe,qt,V.count);else if(W.isInstancedBufferGeometry){let vn=W._maxInstanceCount!==void 0?W._maxInstanceCount:1/0,Ie=Math.min(W.instanceCount,vn);Dt.renderInstances(Pe,qt,Ie)}else Dt.render(Pe,qt)};function Ap(A,O,W,H){I!==null&&A.isNodeMaterial&&I.setObject(H,A),ae===!0&&J.setState(A,W,!1),A.transparent===!0&&A.side===an&&A.forceSinglePass===!1?(A.side=pn,A.needsUpdate=!0,Oo(A,O,H),A.side=kn,A.needsUpdate=!0,Oo(A,O,H),A.side=an):Oo(A,O,H)}this.compile=function(A,O,W=null){W===null&&(W=A),I!==null&&I.renderStart(A,O,W),b=Z.get(W),b.init(O),w.push(b),W.traverseVisible(function(V){V.isLight&&V.layers.test(O.layers)&&(b.pushLight(V),V.castShadow&&b.pushShadow(V))}),A!==W&&A.traverseVisible(function(V){V.isLight&&V.layers.test(O.layers)&&(b.pushLight(V),V.castShadow&&b.pushShadow(V))}),b.setupLights(),I!==null&&I.updateLights(b.state.lightsArray),Ee=this.localClippingEnabled,ae=J.init(this.clippingPlanes,Ee),ae===!0&&J.setGlobalState(this.clippingPlanes,O),I!==null&&ue.render(b.state.shadowsArray,W,O);let H=new Set;return A.traverse(function(V){if(!(V.isMesh||V.isPoints||V.isLine||V.isSprite))return;let pe=V.material;if(pe)if(Array.isArray(pe))for(let Ce=0;Ce<pe.length;Ce++){let me=pe[Ce];Ap(me,W,O,V),H.add(me)}else Ap(pe,W,O,V),H.add(pe)}),b=w.pop(),I!==null&&I.renderEnd(),H},this.compileAsync=function(A,O,W=null){let H=this.compile(A,O,W);return new Promise(V=>{function pe(){if(H.forEach(function(Ce){let we=ze.get(Ce).currentProgram;(we===void 0||we.isReady())&&H.delete(Ce)}),H.size===0){V(A);return}setTimeout(pe,10)}dt.get("KHR_parallel_shader_compile")!==null?pe():setTimeout(pe,10)})};let nu=null;function J0(A){nu&&nu(A)}function Rp(){Us.stop()}function Cp(){Us.start()}let Us=new Wg;Us.setAnimationLoop(J0),typeof self<"u"&&Us.setContext(self),this.setAnimationLoop=function(A){nu=A,re.setAnimationLoop(A),A===null?Us.stop():Us.start()},re.addEventListener("sessionstart",Rp),re.addEventListener("sessionend",Cp),this.render=function(A,O){if(O!==void 0&&O.isCamera!==!0){He("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(U===!0)return;I!==null&&I.renderStart(A,O);let W=re.enabled===!0&&re.isPresenting===!0,H=L!==null&&(Q===null||W)&&L.begin(C,Q);if(A.matrixWorldAutoUpdate===!0&&A.updateMatrixWorld(),O.parent===null&&O.matrixWorldAutoUpdate===!0&&O.updateMatrixWorld(),re.enabled===!0&&re.isPresenting===!0&&(L===null||L.isCompositing()===!1)&&(re.cameraAutoUpdate===!0&&re.updateCamera(O),O=re.getCamera()),A.isScene===!0&&A.onBeforeRender(C,A,O,Q),b=Z.get(A,w.length),b.init(O),b.state.textureUnits=$e.getTextureUnits(),w.push(b),ge.multiplyMatrices(O.projectionMatrix,O.matrixWorldInverse),O.isArrayCamera?he.setFromArrayCamera(O):te.setFromProjectionMatrix(ge,Qn,O.reversedDepth),Ee=this.localClippingEnabled,ae=J.init(this.clippingPlanes,Ee),S=fe.get(A,x.length),S.init(),x.push(S),this.info.render.frame++,re.enabled===!0&&re.isPresenting===!0){let Ce=C.xr.getDepthSensingMesh();Ce!==null&&iu(Ce,O,-1/0,C.sortObjects)}iu(A,O,0,C.sortObjects),S.finish(),I!==null&&I.updateLights(b.state.lightsArray),C.sortObjects===!0&&S.sort(ke,Bt),gt=re.enabled===!1||re.isPresenting===!1||re.hasDepthSensing()===!1,gt&&Re.addToRenderList(S,A),this.info.autoReset===!0&&this.info.reset(),ae===!0&&J.beginShadows();let V=b.state.shadowsArray;if(ue.render(V,A,O),ae===!0&&J.endShadows(),(H&&L.hasRenderPass())===!1){let Ce=S.opaque,me=S.transmissive;if(b.setupLights(),O.isArrayCamera){let we=O.cameras;if(me.length>0)for(let Ue=0,Ye=we.length;Ue<Ye;Ue++){let xt=we[Ue];Pp(Ce,me,A,xt)}gt&&Re.render(A);for(let Ue=0,Ye=we.length;Ue<Ye;Ue++){let xt=we[Ue];Ip(S,A,xt,xt.viewport)}}else me.length>0&&Pp(Ce,me,A,O),gt&&Re.render(A),Ip(S,A,O)}Q!==null&&G===0&&($e.updateMultisampleRenderTarget(Q),$e.updateRenderTargetMipmap(Q)),H&&L.end(C),A.isScene===!0&&A.onAfterRender(C,A,O),xe.resetDefaultState(),X=-1,ee=null,w.pop(),w.length>0?(b=w[w.length-1],$e.setTextureUnits(b.state.textureUnits),ae===!0&&J.setGlobalState(C.clippingPlanes,b.state.camera)):b=null,x.pop(),x.length>0?S=x[x.length-1]:S=null,I!==null&&I.renderEnd()};function iu(A,O,W,H){if(A.visible===!1)return;if(A.layers.test(O.layers)){if(A.isGroup)W=A.renderOrder;else if(A.isLOD)A.autoUpdate===!0&&A.update(O);else if(A.isLight)b.pushLight(A),A.castShadow&&b.pushShadow(A);else if(A.isSprite){let Ce=O.isArrayCamera?he:te;if(!A.frustumCulled||A.intersectsFrustum(Ce)){H&&De.setFromMatrixPosition(A.matrixWorld).applyMatrix4(ge);let me=ie.update(A),we=A.material;we.visible&&S.push(A,me,we,W,De.z,null,O)}}else if(A.isMesh||A.isLine||A.isPoints){let Ce=O.isArrayCamera?he:te;if(!A.frustumCulled||A.intersectsFrustum(Ce)){let me=ie.update(A),we=A.material;if(H&&(A.boundingSphere!==void 0?(A.boundingSphere===null&&A.computeBoundingSphere(),De.copy(A.boundingSphere.center)):(me.boundingSphere===null&&me.computeBoundingSphere(),De.copy(me.boundingSphere.center)),De.applyMatrix4(A.matrixWorld).applyMatrix4(ge)),Array.isArray(we)){let Ue=me.groups;for(let Ye=0,xt=Ue.length;Ye<xt;Ye++){let Pe=Ue[Ye],ft=we[Pe.materialIndex];ft&&ft.visible&&S.push(A,me,ft,W,De.z,Pe,O)}}else we.visible&&S.push(A,me,we,W,De.z,null,O)}}}let pe=A.children;for(let Ce=0,me=pe.length;Ce<me;Ce++)iu(pe[Ce],O,W,H)}function Ip(A,O,W,H){let{opaque:V,transmissive:pe,transparent:Ce}=A;b.setupLightsView(W),ae===!0&&J.setGlobalState(C.clippingPlanes,W),H&&le.viewport(de.copy(H)),V.length>0&&pl(V,O,W),pe.length>0&&pl(pe,O,W),Ce.length>0&&pl(Ce,O,W),le.buffers.depth.setTest(!0),le.buffers.depth.setMask(!0),le.buffers.color.setMask(!0),le.setPolygonOffset(!1)}function Pp(A,O,W,H){if((W.isScene===!0?W.overrideMaterial:null)!==null)return;if(b.state.transmissionRenderTarget[H.id]===void 0){let Pe=dt.has("EXT_color_buffer_half_float")||dt.has("EXT_color_buffer_float");b.state.transmissionRenderTarget[H.id]=new bn(1,1,{generateMipmaps:!0,type:Pe?Kn:Bn,minFilter:Bi,samples:Math.max(4,Nt.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:ct.workingColorSpace})}let pe=b.state.transmissionRenderTarget[H.id],Ce=H.viewport||de;pe.setSize(Ce.z*C.transmissionResolutionScale,Ce.w*C.transmissionResolutionScale);let me=C.getRenderTarget(),we=C.getActiveCubeFace(),Ue=C.getActiveMipmapLevel();C.setRenderTarget(pe),C.getClearColor($),ve=C.getClearAlpha(),ve<1&&C.setClearColor(16777215,.5),C.clear(),gt&&Re.render(W);let Ye=C.toneMapping;C.toneMapping=ki;let xt=H.viewport;if(H.viewport!==void 0&&(H.viewport=void 0),b.setupLightsView(H),ae===!0&&J.setGlobalState(C.clippingPlanes,H),pl(A,W,H),$e.updateMultisampleRenderTarget(pe),$e.updateRenderTargetMipmap(pe),dt.has("WEBGL_multisampled_render_to_texture")===!1){let Pe=!1;for(let ft=0,qt=O.length;ft<qt;ft++){let Ot=O[ft],{object:Dt,geometry:vn,material:Ie,group:An}=Ot;if(Ie.side===an&&Dt.layers.test(H.layers)){let wt=Ie.side;Ie.side=pn,Ie.needsUpdate=!0,Lp(Dt,W,H,vn,Ie,An),Ie.side=wt,Ie.needsUpdate=!0,Pe=!0}}Pe===!0&&($e.updateMultisampleRenderTarget(pe),$e.updateRenderTargetMipmap(pe))}C.setRenderTarget(me,we,Ue),C.setClearColor($,ve),xt!==void 0&&(H.viewport=xt),C.toneMapping=Ye}function pl(A,O,W){let H=O.isScene===!0?O.overrideMaterial:null;for(let V=0,pe=A.length;V<pe;V++){let Ce=A[V],{object:me,geometry:we,group:Ue}=Ce,Ye=Ce.material;Ye.allowOverride===!0&&H!==null&&(Ye=H),me.layers.test(W.layers)&&Lp(me,O,W,we,Ye,Ue)}}function Lp(A,O,W,H,V,pe){I!==null&&V.isNodeMaterial&&I.setObject(A,V),A.onBeforeRender(C,O,W,H,V,pe),A.modelViewMatrix.multiplyMatrices(W.matrixWorldInverse,A.matrixWorld),A.normalMatrix.getNormalMatrix(A.modelViewMatrix),V.onBeforeRender(C,O,W,H,A,pe),V.transparent===!0&&V.side===an&&V.forceSinglePass===!1?(V.side=pn,V.needsUpdate=!0,C.renderBufferDirect(W,O,H,V,A,pe),V.side=kn,V.needsUpdate=!0,C.renderBufferDirect(W,O,H,V,A,pe),V.side=an):C.renderBufferDirect(W,O,H,V,A,pe),A.onAfterRender(C,O,W,H,V,pe)}function Np(A){let O=0;for(let W of A)W.texture!==null&&O++;return O}function Oo(A,O,W){O.isScene!==!0&&(O=ut);let H=ze.get(A),V=b.state.lights,pe=b.state.shadowsArray,Ce=V.state.version,me=j.getParameters(A,V.state,pe,O,W,b.state.lightProbeGridArray),we=j.getProgramCacheKey(me),Ue=H.programs;H.environment=A.isMeshStandardMaterial||A.isMeshLambertMaterial||A.isMeshPhongMaterial?O.environment:null,H.fog=O.fog;let Ye=A.isMeshStandardMaterial||A.isMeshLambertMaterial&&!A.envMap||A.isMeshPhongMaterial&&!A.envMap;H.envMap=R.get(A.envMap||H.environment,Ye),H.envMapRotation=H.environment!==null&&A.envMap===null?O.environmentRotation:A.envMapRotation,Ue===void 0&&(A.addEventListener("dispose",ot),Ue=new Map,H.programs=Ue,H.programVariants=new Map);let xt=Ue.get(we);if(xt!==void 0){if(H.currentProgram===xt&&H.lightsStateVersion===Ce)return Up(A,me),xt}else me.uniforms=j.getUniforms(A),I!==null&&A.isNodeMaterial&&I.build(A,W,me),A.onBeforeCompile(me,C),xt=j.acquireProgram(me,we),Ue.set(we,xt),H.uniforms=me.uniforms;let Pe=H.uniforms;return(!A.isShaderMaterial&&!A.isRawShaderMaterial||A.clipping===!0)&&(Pe.clippingPlanes=J.uniform),Up(A,me),H.needsLights=tx(A),H.lightsStateVersion=Ce,H.needsLights&&(Pe.ambientLightColor.value=V.state.ambient,Pe.sunLights.value=V.state.sun,Pe.sunLightShadows.value=V.state.sunShadow,Pe.directionalLights.value=V.state.directional,Pe.directionalLightShadows.value=V.state.directionalShadow,Pe.spotLights.value=V.state.spot,Pe.spotLightShadows.value=V.state.spotShadow,Pe.rectAreaLights.value=V.state.rectArea,Pe.ltc_1.value=V.state.rectAreaLTC1,Pe.ltc_2.value=V.state.rectAreaLTC2,Pe.pointLights.value=V.state.point,Pe.pointLightShadows.value=V.state.pointShadow,Pe.hemisphereLights.value=V.state.hemi,Pe.sunShadowMatrix.value=V.state.sunShadowMatrix,Pe.sunShadowCascade.value=V.state.sunShadowCascade,Pe.directionalShadowMatrix.value=V.state.directionalShadowMatrix,Pe.spotLightMatrix.value=V.state.spotLightMatrix,Pe.spotLightMap.value=V.state.spotLightMap,Pe.pointShadowMatrix.value=V.state.pointShadowMatrix),H.numLightProbeGrids=Np(b.state.lightProbeGridArray),H.currentProgram=xt,H.uniformsList=null,xt}function j0(A,O,W,H,V){let pe=ze.get(A),Ce=pe.currentProgram.id+","+H+","+V,me=pe.programVariants.get(Ce);return me===void 0?(me=Oo(A,O,W),pe.programVariants.set(Ce,me)):(pe.currentProgram=me,pe.uniformsList=null,pe.outputColorSpace=H,pe.toneMapping=V),me}function Dp(A){if(A.uniformsList===null){let O=A.currentProgram.getUniforms();A.uniformsList=po.seqWithValue(O.seq,A.uniforms)}return A.uniformsList}function Up(A,O){let W=ze.get(A);W.outputColorSpace=O.outputColorSpace,W.batching=O.batching,W.batchingColor=O.batchingColor,W.instancing=O.instancing,W.instancingColor=O.instancingColor,W.instancingMorph=O.instancingMorph,W.skinning=O.skinning,W.morphTargets=O.morphTargets,W.morphNormals=O.morphNormals,W.morphColors=O.morphColors,W.morphTargetsCount=O.morphTargetsCount,W.numClippingPlanes=O.numClippingPlanes,W.numIntersection=O.numClipIntersection,W.vertexAlphas=O.vertexAlphas,W.vertexTangents=O.vertexTangents,W.toneMapping=O.toneMapping}function Q0(A,O,W,H,V){O.isScene!==!0&&(O=ut),$e.resetTextureUnits();let pe=O.fog,Ce=H.isMeshStandardMaterial||H.isMeshLambertMaterial||H.isMeshPhongMaterial?O.environment:null,me=Q===null?C.outputColorSpace:Q.isXRRenderTarget===!0?Q.texture.colorSpace:ct.workingColorSpace,we=H.isMeshStandardMaterial||H.isMeshLambertMaterial&&!H.envMap||H.isMeshPhongMaterial&&!H.envMap,Ue=R.get(H.envMap||Ce,we),Ye=H.vertexColors===!0&&!!W.attributes.color&&W.attributes.color.itemSize===4,xt=!!W.attributes.tangent&&(!!H.normalMap||H.anisotropy>0),Pe=!!W.morphAttributes.position,ft=!!W.morphAttributes.normal,qt=!!W.morphAttributes.color,Ot=ki;H.toneMapped&&(Q===null||Q.isXRRenderTarget===!0)&&(Ot=C.toneMapping);let Dt=W.morphAttributes.position||W.morphAttributes.normal||W.morphAttributes.color,vn=Dt!==void 0?Dt.length:0,Ie=ze.get(H),An=b.state.lights;if(ae===!0&&(Ee===!0||A!==ee)){let zt=A===ee&&H.id===X;J.setState(H,A,zt)}let wt=!1,Os=!1;H.version===Ie.__version?Ie.needsLights&&Ie.lightsStateVersion!==An.state.version||V.isBatchedMesh&&Ie.batching===!1||!V.isBatchedMesh&&Ie.batching===!0||V.isBatchedMesh&&Ie.batchingColor===!0&&V._colorsTexture===null||V.isBatchedMesh&&Ie.batchingColor===!1&&V._colorsTexture!==null||V.isInstancedMesh&&Ie.instancing===!1||!V.isInstancedMesh&&Ie.instancing===!0||V.isSkinnedMesh&&Ie.skinning===!1||!V.isSkinnedMesh&&Ie.skinning===!0||V.isInstancedMesh&&Ie.instancingColor===!0&&V.instanceColor===null||V.isInstancedMesh&&Ie.instancingColor===!1&&V.instanceColor!==null||V.isInstancedMesh&&Ie.instancingMorph===!0&&V.morphTexture===null||V.isInstancedMesh&&Ie.instancingMorph===!1&&V.morphTexture!==null||Ie.envMap!==Ue||H.fog===!0&&Ie.fog!==pe||Ie.numClippingPlanes!==void 0&&(Ie.numClippingPlanes!==J.numPlanes||Ie.numIntersection!==J.numIntersection)||Ie.vertexAlphas!==Ye||Ie.vertexTangents!==xt||Ie.morphTargets!==Pe||Ie.morphNormals!==ft||Ie.morphColors!==qt||Ie.morphTargetsCount!==vn||Ie.numLightProbeGrids!==Np(b.state.lightProbeGridArray)?wt=!0:(Ie.outputColorSpace!==me||Ie.toneMapping!==Ot)&&(Os=!0):(wt=!0,Ie.__version=H.version);let _n=Ie.currentProgram;(wt===!0||Os===!0)&&(_n=Os===!0?j0(H,O,V,me,Ot):Oo(H,O,V),I&&H.isNodeMaterial&&I.onUpdateProgram(H,_n,Ie));let ml=!1,ms=!1,Fs=!1,yt=_n.getUniforms(),hn=Ie.uniforms;if(le.useProgram(_n.program)&&(ml=!0,ms=!0,Fs=!0),H.id!==X&&(X=H.id,ms=!0),ml||ee!==A){le.buffers.depth.getReversed()&&A.reversedDepth!==!0&&(A._reversedDepth=!0,A.updateProjectionMatrix()),yt.setValue(F,"projectionMatrix",A.projectionMatrix),yt.setValue(F,"viewMatrix",A.matrixWorldInverse);let sn=yt.map.cameraPosition;sn!==void 0&&sn.setValue(F,et.setFromMatrixPosition(A.matrixWorld)),Nt.logarithmicDepthBuffer&&yt.setValue(F,"logDepthBufFC",2/(Math.log(A.far+1)/Math.LN2)),(H.isMeshPhongMaterial||H.isMeshToonMaterial||H.isMeshLambertMaterial||H.isMeshBasicMaterial||H.isMeshStandardMaterial||H.isShaderMaterial)&&yt.setValue(F,"isOrthographic",A.isOrthographicCamera===!0),ee!==A&&(ee=A,ms=!0,Fs=!0)}if(Ie.needsLights&&(An.state.sunShadowMap.length>0&&yt.setValue(F,"sunShadowMap",An.state.sunShadowMap,$e),An.state.directionalShadowMap.length>0&&yt.setValue(F,"directionalShadowMap",An.state.directionalShadowMap,$e),An.state.spotShadowMap.length>0&&yt.setValue(F,"spotShadowMap",An.state.spotShadowMap,$e),An.state.pointShadowMap.length>0&&yt.setValue(F,"pointShadowMap",An.state.pointShadowMap,$e)),V.isSkinnedMesh){yt.setOptional(F,V,"bindMatrix"),yt.setOptional(F,V,"bindMatrixInverse");let zt=V.skeleton;zt&&(zt.boneTexture===null&&zt.computeBoneTexture(),yt.setValue(F,"boneTexture",zt.boneTexture,$e))}V.isBatchedMesh&&(yt.setOptional(F,V,"batchingTexture"),yt.setValue(F,"batchingTexture",V._matricesTexture,$e),yt.setOptional(F,V,"batchingIdTexture"),yt.setValue(F,"batchingIdTexture",V._indirectTexture,$e),yt.setOptional(F,V,"batchingColorTexture"),V._colorsTexture!==null&&yt.setValue(F,"batchingColorTexture",V._colorsTexture,$e));let ci=W.morphAttributes;if((ci.position!==void 0||ci.normal!==void 0||ci.color!==void 0)&&P.update(V,W,_n),(ms||Ie.receiveShadow!==V.receiveShadow)&&(Ie.receiveShadow=V.receiveShadow,yt.setValue(F,"receiveShadow",V.receiveShadow)),(H.isMeshStandardMaterial||H.isMeshLambertMaterial||H.isMeshPhongMaterial)&&H.envMap===null&&O.environment!==null&&(hn.envMapIntensity.value=O.environmentIntensity),hn.dfgLUT!==void 0&&(hn.dfgLUT.value=yS()),ms){if(yt.setValue(F,"toneMappingExposure",C.toneMappingExposure),Ie.needsLights&&ex(hn,Fs),pe&&H.fog===!0&&ce.refreshFogUniforms(hn,pe),ce.refreshMaterialUniforms(hn,H,_e,Fe,b.state.transmissionRenderTarget[A.id]),Ie.needsLights&&Ie.numLightProbeGrids>0){let zt=M,sn=0;for(let Ti of b.state.lightProbeGridArray)Ti.texture!==null&&(zt.textures[sn]=Ti.texture,zt.min[sn]=Ti.boundingBox.min,zt.max[sn]=Ti.boundingBox.max,zt.resolution[sn]=Ti.resolution,zt.intensity[sn]=Ti.intensity,sn++);for(let Ti in zt)zt[Ti].length=sn;hn.probesSH.value=zt.textures,hn.probesMin.value=zt.min,hn.probesMax.value=zt.max,hn.probesResolution.value=zt.resolution,hn.probesIntensity.value=zt.intensity}po.upload(F,Dp(Ie),hn,$e)}if(H.isShaderMaterial&&H.uniformsNeedUpdate===!0&&(po.upload(F,Dp(Ie),hn,$e),H.uniformsNeedUpdate=!1),H.isSpriteMaterial&&yt.setValue(F,"center",V.center),yt.setValue(F,"modelViewMatrix",V.modelViewMatrix),yt.setValue(F,"normalMatrix",V.normalMatrix),yt.setValue(F,"modelMatrix",V.matrixWorld),H.uniformsGroups!==void 0){let zt=H.uniformsGroups;for(let sn=0,Ti=zt.length;sn<Ti;sn++){let Fp=zt[sn];ye.update(Fp,_n),ye.bind(Fp,_n)}}return _n}function ex(A,O){A.ambientLightColor.needsUpdate=O,A.sunLights.needsUpdate=O,A.sunLightShadows.needsUpdate=O,A.directionalLights.needsUpdate=O,A.directionalLightShadows.needsUpdate=O,A.pointLights.needsUpdate=O,A.pointLightShadows.needsUpdate=O,A.spotLights.needsUpdate=O,A.spotLightShadows.needsUpdate=O,A.rectAreaLights.needsUpdate=O,A.hemisphereLights.needsUpdate=O}function tx(A){return A.isMeshLambertMaterial||A.isMeshToonMaterial||A.isMeshPhongMaterial||A.isMeshStandardMaterial||A.isShadowMaterial||A.isShaderMaterial&&A.lights===!0}this.getActiveCubeFace=function(){return K},this.getActiveMipmapLevel=function(){return G},this.getRenderTarget=function(){return Q},this.setRenderTargetTextures=function(A,O,W){let H=ze.get(A);H.__autoAllocateDepthBuffer=A.resolveDepthBuffer===!1,H.__autoAllocateDepthBuffer===!1&&(H.__useRenderToTexture=!1),ze.get(A.texture).__webglTexture=O,ze.get(A.depthTexture).__webglTexture=H.__autoAllocateDepthBuffer?void 0:W,H.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(A,O){let W=ze.get(A);W.__webglFramebuffer=O,W.__useDefaultFramebuffer=O===void 0},this.setRenderTarget=function(A,O=0,W=0){Q=A,K=O,G=W;let H=null,V=!1,pe=!1;if(A){let me=ze.get(A);if(me.__useDefaultFramebuffer!==void 0){le.bindFramebuffer(F.FRAMEBUFFER,me.__webglFramebuffer),de.copy(A.viewport),Te.copy(A.scissor),je=A.scissorTest,le.viewport(de),le.scissor(Te),le.setScissorTest(je),X=-1;return}else if(me.__webglFramebuffer===void 0)$e.setupRenderTarget(A);else if(me.__hasExternalTextures)$e.rebindTextures(A,ze.get(A.texture).__webglTexture,ze.get(A.depthTexture).__webglTexture);else if(A.depthBuffer){let Ye=A.depthTexture;if(me.__boundDepthTexture!==Ye){if(Ye!==null&&ze.has(Ye)&&(A.width!==Ye.image.width||A.height!==Ye.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");$e.setupDepthRenderbuffer(A)}}let we=A.texture;(we.isData3DTexture||we.isDataArrayTexture||we.isCompressedArrayTexture)&&(pe=!0);let Ue=ze.get(A).__webglFramebuffer;A.isWebGLCubeRenderTarget?(Array.isArray(Ue[O])?H=Ue[O][W]:H=Ue[O],V=!0):A.samples>0&&$e.useMultisampledRTT(A)===!1?H=ze.get(A).__webglMultisampledFramebuffer:Array.isArray(Ue)?H=Ue[W]:H=Ue,de.copy(A.viewport),Te.copy(A.scissor),je=A.scissorTest}else de.copy(Be).multiplyScalar(_e).round(),Te.copy(lt).multiplyScalar(_e).round(),je=vt;if(W!==0&&(H=D),le.bindFramebuffer(F.FRAMEBUFFER,H)&&le.drawBuffers(A,H),le.viewport(de),le.scissor(Te),le.setScissorTest(je),V){let me=ze.get(A.texture);F.framebufferTexture2D(F.FRAMEBUFFER,F.COLOR_ATTACHMENT0,F.TEXTURE_CUBE_MAP_POSITIVE_X+O,me.__webglTexture,W)}else if(pe){let me=O;for(let we=0;we<A.textures.length;we++){let Ue=ze.get(A.textures[we]);F.framebufferTextureLayer(F.FRAMEBUFFER,F.COLOR_ATTACHMENT0+we,Ue.__webglTexture,W,me)}}else if(A!==null&&W!==0){let me=ze.get(A.texture);F.framebufferTexture2D(F.FRAMEBUFFER,F.COLOR_ATTACHMENT0,F.TEXTURE_2D,me.__webglTexture,W)}X=-1};function Op(A){let O=ze.get(A);return(O.__readFormat!==A.format||O.__readType!==A.type)&&(O.__readFormat=A.format,O.__readType=A.type,O.__formatReadable=Nt.textureFormatReadable(A.format),O.__typeReadable=Nt.textureTypeReadable(A.type)),O}this.readRenderTargetPixels=function(A,O,W,H,V,pe,Ce,me=0){if(!(A&&A.isWebGLRenderTarget)){He("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let we=ze.get(A).__webglFramebuffer;if(A.isWebGLCubeRenderTarget&&Ce!==void 0&&(we=we[Ce]),Array.isArray(we)&&(we=we[0]),we){let Ue=le.getBoundFramebuffer(F.READ_FRAMEBUFFER);le.bindFramebuffer(F.READ_FRAMEBUFFER,we);try{let Ye=A.textures[me],xt=Ye.format,Pe=Ye.type;A.textures.length>1&&F.readBuffer(F.COLOR_ATTACHMENT0+me);let ft=Op(Ye);if(ft.__formatReadable===!1){He("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(ft.__typeReadable===!1){He("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}O>=0&&O<=A.width-H&&W>=0&&W<=A.height-V&&F.readPixels(O,W,H,V,oe.convert(xt),oe.convert(Pe),pe)}finally{le.bindFramebuffer(F.READ_FRAMEBUFFER,Ue)}}},this.readRenderTargetPixelsAsync=async function(A,O,W,H,V,pe,Ce,me=0){if(!(A&&A.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let we=ze.get(A).__webglFramebuffer;if(A.isWebGLCubeRenderTarget&&Ce!==void 0&&(we=we[Ce]),Array.isArray(we)&&(we=we[0]),we)if(O>=0&&O<=A.width-H&&W>=0&&W<=A.height-V){let Ue=le.getBoundFramebuffer(F.READ_FRAMEBUFFER);le.bindFramebuffer(F.READ_FRAMEBUFFER,we);let Ye=A.textures[me],xt=Ye.format,Pe=Ye.type;A.textures.length>1&&F.readBuffer(F.COLOR_ATTACHMENT0+me);let ft=Op(Ye);if(ft.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(ft.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let qt=F.createBuffer();F.bindBuffer(F.PIXEL_PACK_BUFFER,qt),F.bufferData(F.PIXEL_PACK_BUFFER,pe.byteLength,F.STREAM_READ),F.readPixels(O,W,H,V,oe.convert(xt),oe.convert(Pe),0),F.bindBuffer(F.PIXEL_PACK_BUFFER,null),le.bindFramebuffer(F.READ_FRAMEBUFFER,Ue);let Ot=F.fenceSync(F.SYNC_GPU_COMMANDS_COMPLETE,0);return F.flush(),await fg(F,Ot,4),F.bindBuffer(F.PIXEL_PACK_BUFFER,qt),F.getBufferSubData(F.PIXEL_PACK_BUFFER,0,pe),F.bindBuffer(F.PIXEL_PACK_BUFFER,null),F.deleteBuffer(qt),F.deleteSync(Ot),pe}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(A,O=null,W=0){let H=Math.pow(2,-W),V=Math.floor(A.image.width*H),pe=Math.floor(A.image.height*H),Ce=O!==null?O.x:0,me=O!==null?O.y:0;$e.setTexture2D(A,0),le.activeTexture(F.TEXTURE0),F.copyTexSubImage2D(F.TEXTURE_2D,W,0,0,Ce,me,V,pe),le.unbindTexture()},this.copyTextureToTexture=function(A,O,W=null,H=null,V=0,pe=0){let Ce,me,we,Ue,Ye,xt,Pe,ft,qt,Ot=A.isCompressedTexture?A.mipmaps[pe]:A.image;if(W!==null)Ce=W.max.x-W.min.x,me=W.max.y-W.min.y,we=W.isBox3?W.max.z-W.min.z:1,Ue=W.min.x,Ye=W.min.y,xt=W.isBox3?W.min.z:0;else{let yt=Math.pow(2,-V);Ce=Math.floor(A.width*yt),me=Math.floor(A.height*yt),A.isDataArrayTexture?we=Ot.depth:A.isData3DTexture?we=Math.floor(Ot.depth*yt):we=1,Ue=0,Ye=0,xt=0}H!==null?(Pe=H.x,ft=H.y,qt=H.z):(Pe=0,ft=0,qt=0);let Dt=oe.convert(O.format),vn=oe.convert(O.type),Ie;O.isData3DTexture?($e.setTexture3D(O,0),Ie=F.TEXTURE_3D):O.isDataArrayTexture||O.isCompressedArrayTexture?($e.setTexture2DArray(O,0),Ie=F.TEXTURE_2D_ARRAY):($e.setTexture2D(O,0),Ie=F.TEXTURE_2D),le.activeTexture(F.TEXTURE0),le.pixelStorei(F.UNPACK_FLIP_Y_WEBGL,O.flipY),le.pixelStorei(F.UNPACK_PREMULTIPLY_ALPHA_WEBGL,O.premultiplyAlpha),le.pixelStorei(F.UNPACK_ALIGNMENT,O.unpackAlignment);let An=le.getParameter(F.UNPACK_ROW_LENGTH),wt=le.getParameter(F.UNPACK_IMAGE_HEIGHT),Os=le.getParameter(F.UNPACK_SKIP_PIXELS),_n=le.getParameter(F.UNPACK_SKIP_ROWS),ml=le.getParameter(F.UNPACK_SKIP_IMAGES);le.pixelStorei(F.UNPACK_ROW_LENGTH,Ot.width),le.pixelStorei(F.UNPACK_IMAGE_HEIGHT,Ot.height),le.pixelStorei(F.UNPACK_SKIP_PIXELS,Ue),le.pixelStorei(F.UNPACK_SKIP_ROWS,Ye),le.pixelStorei(F.UNPACK_SKIP_IMAGES,xt);let ms=A.isDataArrayTexture||A.isData3DTexture,Fs=O.isDataArrayTexture||O.isData3DTexture;if(A.isDepthTexture){let yt=ze.get(A),hn=ze.get(O),ci=ze.get(yt.__renderTarget),zt=ze.get(hn.__renderTarget);le.bindFramebuffer(F.READ_FRAMEBUFFER,ci.__webglFramebuffer),le.bindFramebuffer(F.DRAW_FRAMEBUFFER,zt.__webglFramebuffer);for(let sn=0;sn<we;sn++)ms&&(F.framebufferTextureLayer(F.READ_FRAMEBUFFER,F.COLOR_ATTACHMENT0,ze.get(A).__webglTexture,V,xt+sn),F.framebufferTextureLayer(F.DRAW_FRAMEBUFFER,F.COLOR_ATTACHMENT0,ze.get(O).__webglTexture,pe,qt+sn)),F.blitFramebuffer(Ue,Ye,Ue+Ce,Ye+me,Pe,ft,Pe+Ce,ft+me,F.DEPTH_BUFFER_BIT,F.NEAREST);le.bindFramebuffer(F.READ_FRAMEBUFFER,null),le.bindFramebuffer(F.DRAW_FRAMEBUFFER,null)}else if(V!==0||A.isRenderTargetTexture||ze.has(A)){let yt=ze.get(A),hn=ze.get(O);le.bindFramebuffer(F.READ_FRAMEBUFFER,k),le.bindFramebuffer(F.DRAW_FRAMEBUFFER,B);for(let ci=0;ci<we;ci++)ms?F.framebufferTextureLayer(F.READ_FRAMEBUFFER,F.COLOR_ATTACHMENT0,yt.__webglTexture,V,xt+ci):F.framebufferTexture2D(F.READ_FRAMEBUFFER,F.COLOR_ATTACHMENT0,F.TEXTURE_2D,yt.__webglTexture,V),Fs?F.framebufferTextureLayer(F.DRAW_FRAMEBUFFER,F.COLOR_ATTACHMENT0,hn.__webglTexture,pe,qt+ci):F.framebufferTexture2D(F.DRAW_FRAMEBUFFER,F.COLOR_ATTACHMENT0,F.TEXTURE_2D,hn.__webglTexture,pe),V!==0?F.blitFramebuffer(Ue,Ye,Ue+Ce,Ye+me,Pe,ft,Pe+Ce,ft+me,F.COLOR_BUFFER_BIT,F.NEAREST):Fs?F.copyTexSubImage3D(Ie,pe,Pe,ft,qt+ci,Ue,Ye,Ce,me):F.copyTexSubImage2D(Ie,pe,Pe,ft,Ue,Ye,Ce,me);le.bindFramebuffer(F.READ_FRAMEBUFFER,null),le.bindFramebuffer(F.DRAW_FRAMEBUFFER,null)}else Fs?A.isDataTexture||A.isData3DTexture?F.texSubImage3D(Ie,pe,Pe,ft,qt,Ce,me,we,Dt,vn,Ot.data):O.isCompressedArrayTexture?F.compressedTexSubImage3D(Ie,pe,Pe,ft,qt,Ot.width,Ot.height,we,Dt,Ot.data):F.texSubImage3D(Ie,pe,Pe,ft,qt,Ce,me,we,Dt,vn,Ot):A.isDataTexture?F.texSubImage2D(F.TEXTURE_2D,pe,Pe,ft,Ce,me,Dt,vn,Ot.data):A.isCompressedTexture?F.compressedTexSubImage2D(F.TEXTURE_2D,pe,Pe,ft,Ot.width,Ot.height,Dt,Ot.data):F.texSubImage2D(F.TEXTURE_2D,pe,Pe,ft,Ce,me,Dt,vn,Ot);le.pixelStorei(F.UNPACK_ROW_LENGTH,An),le.pixelStorei(F.UNPACK_IMAGE_HEIGHT,wt),le.pixelStorei(F.UNPACK_SKIP_PIXELS,Os),le.pixelStorei(F.UNPACK_SKIP_ROWS,_n),le.pixelStorei(F.UNPACK_SKIP_IMAGES,ml),pe===0&&O.generateMipmaps===!0&&O.mipmapsAutoUpdate===!0&&F.generateMipmap(Ie),le.unbindTexture()},this.initRenderTarget=function(A){ze.get(A).__webglFramebuffer===void 0&&$e.setupRenderTarget(A)},this.initTexture=function(A){A.isCubeTexture?$e.setTextureCube(A,0):A.isData3DTexture?$e.setTexture3D(A,0):A.isDataArrayTexture||A.isCompressedArrayTexture?$e.setTexture2DArray(A,0):$e.setTexture2D(A,0),le.unbindTexture()},this.resetState=function(){K=0,G=0,Q=null,le.reset(),xe.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Qn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=ct._getDrawingBufferColorSpace(e),t.unpackColorSpace=ct._getUnpackColorSpace()}};var Df={};Fo(Df,{E:()=>rt,GLASS:()=>fr,MODELS:()=>_o,PV:()=>Cs,SETS:()=>Mt,U:()=>pt,V3:()=>q,blob:()=>BS,bottle:()=>pr,buildParticles:()=>Pf,buildSky:()=>wf,camera:()=>Rt,clamp:()=>Ct,damp:()=>We,finish:()=>yo,flame:()=>Za,glow:()=>Mi,halo:()=>Sf,initRenderer:()=>Rf,ink:()=>Pn,inkedPaper:()=>y0,lampPos:()=>Tn,lerp:()=>zn,liquidMat:()=>Ch,loadModel:()=>bf,loadSet:()=>Mf,mk:()=>gn,model:()=>It,paint:()=>Is,pick:()=>Ah,picture:()=>Nf,puff:()=>Tt,render:()=>Cf,resize:()=>vo,restyle:()=>ls,rnd:()=>Se,scene:()=>mt,setTime:()=>cs,sky:()=>HS,smooth:()=>un,stuff:()=>_i,thumb:()=>Mo,timeOfDay:()=>Ja,updateLight:()=>Af,updateLiquids:()=>M0,updateParticles:()=>Lf,wash:()=>Rh});var i0=new Float64Array(1),t0=new Int32Array(i0.buffer);function s0(i,e=1e-4){e=Math.max(e,Number.EPSILON);let t=i.getIndex(),n=Object.values(i.attributes),s=0;for(let b of n)s+=b.itemSize;let r=n.length>0?n[0].count:0,o=t?t.count:r,l=e*.5,a=Math.pow(10,Math.log10(1/e)),c=l*a,h=new Float64Array(r*s),u=0;for(let b of n){let x=b.itemSize;for(let w=0;w<r;w++)for(let L=0;L<x;L++){let C=Math.trunc(b.getComponent(w,L)*a+c)+0;h[w*s+u+L]=C===C?C:.5}u+=x}let d=1;for(;d<r*2;)d<<=1;let f=d-1,p=new Uint32Array(d).fill(4294967295),_=new Uint32Array(r).fill(4294967295),m=new Uint32Array(r),g=new Uint32Array(o),y=0;for(let b=0;b<o;b++){let x=t?t.getX(b):b,w=_[x];if(w===4294967295){let L=x*s,C=-2128831035;for(let I=0;I<s;I++)i0[0]=h[L+I],C^=t0[0]^t0[1],C=Math.imul(C,2654435761),C^=C>>>16;C=Math.imul(C,2246822507),C^=C>>>13,C=Math.imul(C,3266489909),C^=C>>>16;let U=C&f;for(;;){let I=p[U];if(I===4294967295){m[y]=x,w=y++,p[U]=x;break}let D=I*s,k=!0;for(let B=0;B<s;B++)if(h[D+B]!==h[L+B]){k=!1;break}if(k){w=_[I];break}U=U+1&f}_[x]=w}g[b]=w}let T=m.subarray(0,y),M=new Map,S=i.clone();for(let b in i.attributes)S.setAttribute(b,n0(i.attributes[b],T,M));for(let b in i.morphAttributes)S.morphAttributes[b]=i.morphAttributes[b].map(x=>n0(x,T,M));return S.setIndex(y>65535?new $s(g.buffer,1):new Ks(g,1)),S}function zd(i,e){if(e===pd)return console.warn("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Geometry already defined as triangles."),i;if(e===uo||e===Va){let t=i.getIndex();if(t===null){let r=[],o=i.getAttribute("position");if(o!==void 0){for(let l=0;l<o.count;l++)r.push(l);i.setIndex(r),t=i.getIndex()}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Undefined position attribute. Processing not possible."),i}let n=t.count-2,s=[];if(e===uo)for(let r=1;r<=n;r++)s.push(t.getX(0)),s.push(t.getX(r)),s.push(t.getX(r+1));else for(let r=0;r<n;r++)r%2===0?(s.push(t.getX(r)),s.push(t.getX(r+1)),s.push(t.getX(r+2))):(s.push(t.getX(r+2)),s.push(t.getX(r+1)),s.push(t.getX(r)));return s.length/3!==n&&console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unable to generate correct amount of triangles."),i.setIndex(s),i.clearGroups(),i}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unknown draw mode:",e),i}function n0(i,e,t=new Map){let n=i.isInterleavedBufferAttribute,s=n?i.data:i,r=n?s.stride:i.itemSize,o=n?t.get(s):void 0;if(o===void 0){let a=new s.array.constructor(e.length*r);for(let c=0;c<e.length;c++)for(let h=0;h<r;h++)a[c*r+h]=s.array[e[c]*r+h];o=n?new s.constructor(a,r,s.meshPerAttribute):new i.constructor(a,i.itemSize,i.normalized,i.meshPerAttribute),o.setUsage(s.usage),n&&t.set(s,o)}let l=n?new i.constructor(o,i.itemSize,i.offset,i.normalized):o;return l.name=i.name,n||(l.gpuType=i.gpuType),l}function r0(i){let e=new Map,t=new Map,n=i.clone();return o0(i,n,function(s,r){e.set(r,s),t.set(s,r)}),n.traverse(function(s){if(!s.isSkinnedMesh)return;let r=s,o=e.get(s),l=o.skeleton.bones;r.skeleton=o.skeleton.clone(),r.bindMatrix.copy(o.bindMatrix),r.skeleton.bones=l.map(function(a){return t.get(a)}),r.bind(r.skeleton,r.bindMatrix)}),n}function o0(i,e,t){t(i,e);for(let n=0;n<i.children.length;n++)o0(i.children[n],e.children[n],t)}var Mh=class extends Oi{constructor(e){super(e),this.dracoLoader=null,this.ktx2Loader=null,this.meshoptDecoder=null,this.pluginCallbacks=[],this.register(function(t){return new Yd(t)}),this.register(function(t){return new Kd(t)}),this.register(function(t){return new $d(t)}),this.register(function(t){return new rf(t)}),this.register(function(t){return new of(t)}),this.register(function(t){return new af(t)}),this.register(function(t){return new Jd(t)}),this.register(function(t){return new jd(t)}),this.register(function(t){return new Qd(t)}),this.register(function(t){return new ef(t)}),this.register(function(t){return new qd(t)}),this.register(function(t){return new tf(t)}),this.register(function(t){return new Zd(t)}),this.register(function(t){return new sf(t)}),this.register(function(t){return new nf(t)}),this.register(function(t){return new Wd(t)}),this.register(function(t){return new bh(t,ht.EXT_MESHOPT_COMPRESSION)}),this.register(function(t){return new bh(t,ht.KHR_MESHOPT_COMPRESSION)}),this.register(function(t){return new lf(t)})}load(e,t,n,s){let r=this,o;if(this.resourcePath!=="")o=this.resourcePath;else if(this.path!==""){let c=os.extractUrlBase(e);o=os.resolveURL(c,this.path)}else o=os.extractUrlBase(e);this.manager.itemStart(e);let l=function(c){s?s(c):console.error(c),r.manager.itemError(e),r.manager.itemEnd(e)},a=new no(this.manager);a.setPriority(this.priority),a.setCache(this.cache),a.setPath(this.path),a.setResponseType("arraybuffer"),a.setRequestHeader(this.requestHeader),a.setWithCredentials(this.withCredentials),a.load(e,function(c){try{r.parse(c,o,function(h){t(h),r.manager.itemEnd(e)},l)}catch(h){l(h)}},n,l)}setDRACOLoader(e){return this.dracoLoader=e,this}setKTX2Loader(e){return this.ktx2Loader=e,this}setMeshoptDecoder(e){return this.meshoptDecoder=e,this}register(e){return this.pluginCallbacks.indexOf(e)===-1&&this.pluginCallbacks.push(e),this}unregister(e){return this.pluginCallbacks.indexOf(e)!==-1&&this.pluginCallbacks.splice(this.pluginCallbacks.indexOf(e),1),this}parse(e,t,n,s){let r,o={},l={},a=new TextDecoder;if(typeof e=="string")r=JSON.parse(e);else if(e instanceof ArrayBuffer)if(a.decode(new Uint8Array(e,0,4))===u0){try{o[ht.KHR_BINARY_GLTF]=new cf(e)}catch(u){s&&s(u);return}r=JSON.parse(o[ht.KHR_BINARY_GLTF].content)}else r=JSON.parse(a.decode(e));else r=e;if(r.asset===void 0||r.asset.version[0]<2){s&&s(new Error("THREE.GLTFLoader: Unsupported asset. glTF versions >=2.0 are supported."));return}let c=new gf(r,{path:t||this.resourcePath||"",crossOrigin:this.crossOrigin,priority:this.priority,cache:this.cache,withCredentials:this.withCredentials,requestHeader:this.requestHeader,manager:this.manager,ktx2Loader:this.ktx2Loader,meshoptDecoder:this.meshoptDecoder});c.fileLoader.setRequestHeader(this.requestHeader);for(let h=0;h<this.pluginCallbacks.length;h++){let u=this.pluginCallbacks[h](c);u.name||console.error("THREE.GLTFLoader: Invalid plugin found: missing name"),l[u.name]=u,o[u.name]=!0}if(r.extensionsUsed)for(let h=0;h<r.extensionsUsed.length;++h){let u=r.extensionsUsed[h],d=r.extensionsRequired||[];switch(u){case ht.KHR_MATERIALS_UNLIT:o[u]=new Xd;break;case ht.KHR_DRACO_MESH_COMPRESSION:o[u]=new hf(r,this.dracoLoader);break;case ht.KHR_TEXTURE_TRANSFORM:o[u]=new uf;break;case ht.KHR_MESH_QUANTIZATION:o[u]=new df;break;default:d.indexOf(u)>=0&&l[u]===void 0&&console.warn('THREE.GLTFLoader: Unknown extension "'+u+'".')}}c.setExtensions(o),c.setPlugins(l),c.parse(n,s)}parseAsync(e,t){let n=this;return new Promise(function(s,r){n.parse(e,t,s,r)})}};function MS(){let i={};return{get:function(e){return i[e]},add:function(e,t){i[e]=t},remove:function(e){delete i[e]},removeAll:function(){i={}}}}function Vt(i,e,t){let n=i.json.materials[e];return n.extensions&&n.extensions[t]?n.extensions[t]:null}var ht={KHR_BINARY_GLTF:"KHR_binary_glTF",KHR_DRACO_MESH_COMPRESSION:"KHR_draco_mesh_compression",KHR_LIGHTS_PUNCTUAL:"KHR_lights_punctual",KHR_MATERIALS_CLEARCOAT:"KHR_materials_clearcoat",KHR_MATERIALS_DIFFUSE_ROUGHNESS:"KHR_materials_diffuse_roughness",KHR_MATERIALS_DISPERSION:"KHR_materials_dispersion",KHR_MATERIALS_IOR:"KHR_materials_ior",KHR_MATERIALS_SHEEN:"KHR_materials_sheen",KHR_MATERIALS_SPECULAR:"KHR_materials_specular",KHR_MATERIALS_TRANSMISSION:"KHR_materials_transmission",KHR_MATERIALS_IRIDESCENCE:"KHR_materials_iridescence",KHR_MATERIALS_ANISOTROPY:"KHR_materials_anisotropy",KHR_MATERIALS_UNLIT:"KHR_materials_unlit",KHR_MATERIALS_VOLUME:"KHR_materials_volume",KHR_TEXTURE_BASISU:"KHR_texture_basisu",KHR_TEXTURE_TRANSFORM:"KHR_texture_transform",KHR_MESH_QUANTIZATION:"KHR_mesh_quantization",KHR_MATERIALS_EMISSIVE_STRENGTH:"KHR_materials_emissive_strength",EXT_MATERIALS_BUMP:"EXT_materials_bump",EXT_TEXTURE_WEBP:"EXT_texture_webp",EXT_TEXTURE_AVIF:"EXT_texture_avif",EXT_MESHOPT_COMPRESSION:"EXT_meshopt_compression",KHR_MESHOPT_COMPRESSION:"KHR_meshopt_compression",EXT_MESH_GPU_INSTANCING:"EXT_mesh_gpu_instancing"},Wd=class{constructor(e){this.parser=e,this.name=ht.KHR_LIGHTS_PUNCTUAL,this.cache={refs:{},uses:{}}}_markDefs(){let e=this.parser,t=this.parser.json.nodes||[];for(let n=0,s=t.length;n<s;n++){let r=t[n];r.extensions&&r.extensions[this.name]&&r.extensions[this.name].light!==void 0&&e._addNodeRef(this.cache,r.extensions[this.name].light)}}_loadLight(e){let t=this.parser,n="light:"+e,s=t.cache.get(n);if(s)return s;let r=t.json,a=((r.extensions&&r.extensions[this.name]||{}).lights||[])[e],c,h=new Oe(16777215);a.color!==void 0&&h.setRGB(a.color[0],a.color[1],a.color[2],fn);let u=a.range!==void 0?a.range:0;switch(a.type){case"directional":c=new Aa(h),c.target.position.set(0,0,-1),c.add(c.target);break;case"point":c=new Ea(h),c.distance=u;break;case"spot":c=new Ta(h),c.distance=u,a.spot=a.spot||{},a.spot.innerConeAngle=a.spot.innerConeAngle!==void 0?a.spot.innerConeAngle:0,a.spot.outerConeAngle=a.spot.outerConeAngle!==void 0?a.spot.outerConeAngle:Math.PI/4,c.angle=a.spot.outerConeAngle,c.penumbra=1-a.spot.innerConeAngle/a.spot.outerConeAngle,c.target.position.set(0,0,-1),c.add(c.target);break;default:throw new Error("THREE.GLTFLoader: Unexpected light type: "+a.type)}return c.position.set(0,0,0),Vi(c,a),a.intensity!==void 0&&(c.intensity=a.intensity),c.name=t.createUniqueName(a.name||"light_"+e),s=Promise.resolve(c),t.cache.add(n,s),s}getDependency(e,t){if(e==="light")return this._loadLight(t)}createNodeAttachment(e){let t=this,n=this.parser,r=n.json.nodes[e],l=(r.extensions&&r.extensions[this.name]||{}).light;return l===void 0?null:this._loadLight(l).then(function(a){return n._getNodeRef(t.cache,l,a)})}},Xd=class{constructor(){this.name=ht.KHR_MATERIALS_UNLIT}getMaterialType(){return Pi}extendParams(e,t,n){let s=[];e.color=new Oe(1,1,1),e.opacity=1;let r=t.pbrMetallicRoughness;if(r){if(Array.isArray(r.baseColorFactor)){let o=r.baseColorFactor;e.color.setRGB(o[0],o[1],o[2],fn),e.opacity=o[3]}r.baseColorTexture!==void 0&&s.push(n.assignTexture(e,"map",r.baseColorTexture,rn))}return Promise.all(s)}},qd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_EMISSIVE_STRENGTH}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);return n===null||n.emissiveStrength!==void 0&&(t.emissiveIntensity=n.emissiveStrength),Promise.resolve()}},Yd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_CLEARCOAT}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];if(n.clearcoatFactor!==void 0&&(t.clearcoat=n.clearcoatFactor),n.clearcoatTexture!==void 0&&s.push(this.parser.assignTexture(t,"clearcoatMap",n.clearcoatTexture)),n.clearcoatRoughnessFactor!==void 0&&(t.clearcoatRoughness=n.clearcoatRoughnessFactor),n.clearcoatRoughnessTexture!==void 0&&s.push(this.parser.assignTexture(t,"clearcoatRoughnessMap",n.clearcoatRoughnessTexture)),n.clearcoatNormalTexture!==void 0&&(s.push(this.parser.assignTexture(t,"clearcoatNormalMap",n.clearcoatNormalTexture)),n.clearcoatNormalTexture.scale!==void 0)){let r=n.clearcoatNormalTexture.scale;t.clearcoatNormalScale=new ne(r,r)}return Promise.all(s)}},Kd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_DIFFUSE_ROUGHNESS}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];return t.diffuseRoughness=n.diffuseRoughnessFactor!==void 0?n.diffuseRoughnessFactor:0,n.diffuseRoughnessTexture!==void 0&&s.push(this.parser.assignTexture(t,"diffuseRoughnessMap",n.diffuseRoughnessTexture)),Promise.all(s)}},$d=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_DISPERSION}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);return n===null||(t.dispersion=n.dispersion!==void 0?n.dispersion:0),Promise.resolve()}},Zd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_IRIDESCENCE}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];return n.iridescenceFactor!==void 0&&(t.iridescence=n.iridescenceFactor),n.iridescenceTexture!==void 0&&s.push(this.parser.assignTexture(t,"iridescenceMap",n.iridescenceTexture)),n.iridescenceIor!==void 0&&(t.iridescenceIOR=n.iridescenceIor),n.iridescenceThicknessMinimum!==void 0&&(t.iridescenceThicknessMinimum=n.iridescenceThicknessMinimum),n.iridescenceThicknessMaximum!==void 0&&(t.iridescenceThicknessMaximum=n.iridescenceThicknessMaximum),n.iridescenceThicknessTexture!==void 0&&s.push(this.parser.assignTexture(t,"iridescenceThicknessMap",n.iridescenceThicknessTexture)),Promise.all(s)}},Jd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_SHEEN}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];if(t.sheenColor=new Oe(0,0,0),t.sheenRoughness=0,t.sheen=1,n.sheenColorFactor!==void 0){let r=n.sheenColorFactor;t.sheenColor.setRGB(r[0],r[1],r[2],fn)}return n.sheenRoughnessFactor!==void 0&&(t.sheenRoughness=n.sheenRoughnessFactor),n.sheenColorTexture!==void 0&&s.push(this.parser.assignTexture(t,"sheenColorMap",n.sheenColorTexture,rn)),n.sheenRoughnessTexture!==void 0&&s.push(this.parser.assignTexture(t,"sheenRoughnessMap",n.sheenRoughnessTexture)),Promise.all(s)}},jd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_TRANSMISSION}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];return n.transmissionFactor!==void 0&&(t.transmission=n.transmissionFactor),n.transmissionTexture!==void 0&&s.push(this.parser.assignTexture(t,"transmissionMap",n.transmissionTexture)),Promise.all(s)}},Qd=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_VOLUME}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];t.thickness=n.thicknessFactor!==void 0?n.thicknessFactor:0,n.thicknessTexture!==void 0&&s.push(this.parser.assignTexture(t,"thicknessMap",n.thicknessTexture)),t.attenuationDistance=n.attenuationDistance||1/0;let r=n.attenuationColor||[1,1,1];return t.attenuationColor=new Oe().setRGB(r[0],r[1],r[2],fn),Promise.all(s)}},ef=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_IOR}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);return n===null||(t.ior=n.ior!==void 0?n.ior:1.5,t.ior===0&&(t.ior=1e3)),Promise.resolve()}},tf=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_SPECULAR}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];t.specularIntensity=n.specularFactor!==void 0?n.specularFactor:1,n.specularTexture!==void 0&&s.push(this.parser.assignTexture(t,"specularIntensityMap",n.specularTexture));let r=n.specularColorFactor||[1,1,1];return t.specularColor=new Oe().setRGB(r[0],r[1],r[2],fn),n.specularColorTexture!==void 0&&s.push(this.parser.assignTexture(t,"specularColorMap",n.specularColorTexture,rn)),Promise.all(s)}},nf=class{constructor(e){this.parser=e,this.name=ht.EXT_MATERIALS_BUMP}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];return t.bumpScale=n.bumpFactor!==void 0?n.bumpFactor:1,n.bumpTexture!==void 0&&s.push(this.parser.assignTexture(t,"bumpMap",n.bumpTexture)),Promise.all(s)}},sf=class{constructor(e){this.parser=e,this.name=ht.KHR_MATERIALS_ANISOTROPY}getMaterialType(e){return Vt(this.parser,e,this.name)!==null?In:null}extendMaterialParams(e,t){let n=Vt(this.parser,e,this.name);if(n===null)return Promise.resolve();let s=[];return n.anisotropyStrength!==void 0&&(t.anisotropy=n.anisotropyStrength),n.anisotropyRotation!==void 0&&(t.anisotropyRotation=n.anisotropyRotation),n.anisotropyTexture!==void 0&&s.push(this.parser.assignTexture(t,"anisotropyMap",n.anisotropyTexture)),Promise.all(s)}},rf=class{constructor(e){this.parser=e,this.name=ht.KHR_TEXTURE_BASISU}loadTexture(e){let t=this.parser,n=t.json,s=n.textures[e];if(!s.extensions||!s.extensions[this.name])return null;let r=s.extensions[this.name],o=t.options.ktx2Loader;if(!o){if(n.extensionsRequired&&n.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setKTX2Loader must be called before loading KTX2 textures");return null}return t.loadTextureImage(e,r.source,o)}},of=class{constructor(e){this.parser=e,this.name=ht.EXT_TEXTURE_WEBP}loadTexture(e){let t=this.name,n=this.parser,s=n.json,r=s.textures[e];if(!r.extensions||!r.extensions[t])return null;let o=r.extensions[t],l=s.images[o.source],a=n.textureLoader;if(l.uri){let c=n.options.manager.getHandler(l.uri);c!==null&&(a=c)}return n.loadTextureImage(e,o.source,a)}},af=class{constructor(e){this.parser=e,this.name=ht.EXT_TEXTURE_AVIF}loadTexture(e){let t=this.name,n=this.parser,s=n.json,r=s.textures[e];if(!r.extensions||!r.extensions[t])return null;let o=r.extensions[t],l=s.images[o.source],a=n.textureLoader;if(l.uri){let c=n.options.manager.getHandler(l.uri);c!==null&&(a=c)}return n.loadTextureImage(e,o.source,a)}},bh=class{constructor(e,t){this.name=t,this.parser=e}loadBufferView(e){let t=this.parser.json,n=t.bufferViews[e];if(n.extensions&&n.extensions[this.name]){let s=n.extensions[this.name],r=this.parser.getDependency("buffer",s.buffer),o=this.parser.options.meshoptDecoder;if(!o||!o.supported){if(t.extensionsRequired&&t.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setMeshoptDecoder must be called before loading compressed files");return null}return r.then(function(l){let a=s.byteOffset||0,c=s.byteLength||0,h=s.count,u=s.byteStride,d=new Uint8Array(l,a,c);return o.decodeGltfBufferAsync?o.decodeGltfBufferAsync(h,u,d,s.mode,s.filter).then(function(f){return f.buffer}):o.ready.then(function(){let f=new ArrayBuffer(h*u);return o.decodeGltfBuffer(new Uint8Array(f),h,u,d,s.mode,s.filter),f})})}else return null}},lf=class{constructor(e){this.name=ht.EXT_MESH_GPU_INSTANCING,this.parser=e}createNodeMesh(e){let t=this.parser.json,n=t.nodes[e];if(!n.extensions||!n.extensions[this.name]||n.mesh===void 0)return null;let s=t.meshes[n.mesh];for(let c of s.primitives)if(c.mode!==ni.TRIANGLES&&c.mode!==ni.TRIANGLE_STRIP&&c.mode!==ni.TRIANGLE_FAN&&c.mode!==void 0)return null;let o=n.extensions[this.name].attributes,l=[],a={};for(let c in o)l.push(this.parser.getDependency("accessor",o[c]).then(h=>(a[c]=h,a[c])));return l.length<1?null:(l.push(this.parser.createNodeMesh(e)),Promise.all(l).then(c=>{let h=c.pop(),u=h.isGroup?h.children:[h],d=c[0].count,f=[];for(let p of u){let _=new Ge,m=new N,g=new tn,y=new N(1,1,1),T=new Li(p.geometry,p.material,d);for(let S=0;S<d;S++)a.TRANSLATION&&m.fromBufferAttribute(a.TRANSLATION,S),a.ROTATION&&g.fromBufferAttribute(a.ROTATION,S),a.SCALE&&y.fromBufferAttribute(a.SCALE,S),T.setMatrixAt(S,_.compose(m,g,y));let M=null;for(let S in a)if(S==="_COLOR_0"){let b=a[S];T.instanceColor=new es(b.array,b.itemSize,b.normalized)}else if(S!=="TRANSLATION"&&S!=="ROTATION"&&S!=="SCALE"){if(M===null){let x=T.geometry;M=new Lt,M.name=x.name;for(let w in x.attributes)M.setAttribute(w,x.attributes[w]);for(let w in x.morphAttributes)M.morphAttributes[w]=x.morphAttributes[w];x.index!==null&&M.setIndex(x.index),M.morphTargetsRelative=x.morphTargetsRelative;for(let w of x.groups)M.addGroup(w.start,w.count,w.materialIndex);x.boundingBox!==null&&(M.boundingBox=x.boundingBox.clone()),x.boundingSphere!==null&&(M.boundingSphere=x.boundingSphere.clone()),M.drawRange.start=x.drawRange.start,M.drawRange.count=x.drawRange.count,M.userData=Object.assign({},x.userData),T.geometry=M}let b=a[S];M.setAttribute(S,new es(b.array,b.itemSize,b.normalized))}$t.prototype.copy.call(T,p),this.parser.assignFinalMaterial(T),f.push(T)}return h.isGroup?(h.clear(),h.add(...f),h):f[0]}))}},u0="glTF",Ka=12,a0={JSON:1313821514,BIN:5130562},cf=class{constructor(e){this.name=ht.KHR_BINARY_GLTF,this.content=null,this.body=null;let t=new DataView(e,0,Ka),n=new TextDecoder;if(this.header={magic:n.decode(new Uint8Array(e.slice(0,4))),version:t.getUint32(4,!0),length:t.getUint32(8,!0)},this.header.magic!==u0)throw new Error("THREE.GLTFLoader: Unsupported glTF-Binary header.");if(this.header.version<2)throw new Error("THREE.GLTFLoader: Legacy binary file detected.");let s=this.header.length-Ka,r=new DataView(e,Ka),o=0;for(;o<s;){let l=r.getUint32(o,!0);o+=4;let a=r.getUint32(o,!0);if(o+=4,a===a0.JSON){let c=new Uint8Array(e,Ka+o,l);this.content=n.decode(c)}else if(a===a0.BIN){let c=Ka+o;this.body=e.slice(c,c+l)}o+=l}if(this.content===null)throw new Error("THREE.GLTFLoader: JSON content not found.")}},hf=class{constructor(e,t){if(!t)throw new Error("THREE.GLTFLoader: No DRACOLoader instance provided.");this.name=ht.KHR_DRACO_MESH_COMPRESSION,this.json=e,this.dracoLoader=t,this.dracoLoader.preload()}decodePrimitive(e,t){let n=this.json,s=this.dracoLoader,r=e.extensions[this.name].bufferView,o=e.extensions[this.name].attributes,l={},a={},c={};for(let h in o){let u=pf[h]||h.toLowerCase();l[u]=o[h]}for(let h in e.attributes){let u=pf[h]||h.toLowerCase();if(o[h]!==void 0){let d=n.accessors[e.attributes[h]],f=xo[d.componentType];c[u]=f.name,a[u]=d.normalized===!0}}return t.getDependency("bufferView",r).then(function(h){return new Promise(function(u,d){s.decodeDracoFile(h,function(f){for(let p in f.attributes){let _=f.attributes[p],m=a[p];m!==void 0&&(_.normalized=m)}u(f)},l,c,fn,d)})})}},uf=class{constructor(){this.name=ht.KHR_TEXTURE_TRANSFORM}extendTexture(e,t){if((t.texCoord===void 0||t.texCoord===e.channel)&&t.offset===void 0&&t.rotation===void 0&&t.scale===void 0)return e;if(e=e.clone(),t.texCoord!==void 0&&(e.channel=t.texCoord),t.offset!==void 0&&e.offset.fromArray(t.offset),t.rotation!==void 0&&(e.rotation=t.rotation),t.scale!==void 0&&e.repeat.fromArray(t.scale),t.rotation!==void 0){let n=Math.cos(e.rotation),s=Math.sin(e.rotation);e.matrix.set(e.repeat.x*n,e.repeat.y*s,e.offset.x,-e.repeat.x*s,e.repeat.y*n,e.offset.y,0,0,1),e.matrixAutoUpdate=!1}return e.needsUpdate=!0,e}},df=class{constructor(){this.name=ht.KHR_MESH_QUANTIZATION}},Sh=class extends Ui{constructor(e,t,n,s){super(e,t,n,s)}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=e*s*3+s;for(let o=0;o!==s;o++)t[o]=n[r+o];return t}interpolate_(e,t,n,s){let r=this.resultBuffer,o=this.sampleValues,l=this.valueSize,a=l*2,c=l*3,h=s-t,u=(n-t)/h,d=u*u,f=d*u,p=e*c,_=p-c,m=-2*f+3*d,g=f-d,y=1-m,T=g-d+u;for(let M=0;M!==l;M++){let S=o[_+M+l],b=o[_+M+a]*h,x=o[p+M+l],w=o[p+M]*h;r[M]=y*S+T*b+m*x+g*w}return r}},bS=new tn,ff=class extends Sh{interpolate_(e,t,n,s){let r=super.interpolate_(e,t,n,s);return bS.fromArray(r).normalize().toArray(r),r}},ni={FLOAT:5126,FLOAT_MAT3:35675,FLOAT_MAT4:35676,FLOAT_VEC2:35664,FLOAT_VEC3:35665,FLOAT_VEC4:35666,LINEAR:9729,REPEAT:10497,SAMPLER_2D:35678,POINTS:0,LINES:1,LINE_LOOP:2,LINE_STRIP:3,TRIANGLES:4,TRIANGLE_STRIP:5,TRIANGLE_FAN:6,UNSIGNED_BYTE:5121,UNSIGNED_SHORT:5123},xo={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},l0={9728:Pt,9729:Yt,9984:lo,9985:Ac,9986:Oa,9987:Bi},c0={33071:jn,33648:kr,10497:Ms},Hd={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT2:4,MAT3:9,MAT4:16},pf={POSITION:"position",NORMAL:"normal",TANGENT:"tangent",TEXCOORD_0:"uv",TEXCOORD_1:"uv1",TEXCOORD_2:"uv2",TEXCOORD_3:"uv3",COLOR_0:"color",WEIGHTS_0:"skinWeight",JOINTS_0:"skinIndex"},As={scale:"scale",translation:"position",rotation:"quaternion",weights:"morphTargetInfluences"},SS={CUBICSPLINE:void 0,LINEAR:Xs,STEP:Ws},Gd={OPAQUE:"OPAQUE",MASK:"MASK",BLEND:"BLEND"};function wS(i){return i.DefaultMaterial===void 0&&(i.DefaultMaterial=new ir({color:16777215,emissive:0,metalness:1,roughness:1,transparent:!1,depthTest:!0,side:kn})),i.DefaultMaterial}function hr(i,e,t){for(let n in t.extensions)i[n]===void 0&&(e.userData.gltfExtensions=e.userData.gltfExtensions||{},e.userData.gltfExtensions[n]=t.extensions[n])}function Vi(i,e){e.extras!==void 0&&(typeof e.extras=="object"?Object.assign(i.userData,e.extras):console.warn("THREE.GLTFLoader: Ignoring primitive type .extras, "+e.extras))}function TS(i,e,t){let n=!1,s=!1,r=!1;for(let c=0,h=e.length;c<h;c++){let u=e[c];if(u.POSITION!==void 0&&(n=!0),u.NORMAL!==void 0&&(s=!0),u.COLOR_0!==void 0&&(r=!0),n&&s&&r)break}if(!n&&!s&&!r)return Promise.resolve(i);let o=[],l=[],a=[];for(let c=0,h=e.length;c<h;c++){let u=e[c];if(n){let d=u.POSITION!==void 0?t.getDependency("accessor",u.POSITION):i.attributes.position;o.push(d)}if(s){let d=u.NORMAL!==void 0?t.getDependency("accessor",u.NORMAL):i.attributes.normal;l.push(d)}if(r){let d=u.COLOR_0!==void 0?t.getDependency("accessor",u.COLOR_0):i.attributes.color;a.push(d)}}return Promise.all([Promise.all(o),Promise.all(l),Promise.all(a)]).then(function(c){let h=c[0],u=c[1],d=c[2];return n&&(i.morphAttributes.position=h),s&&(i.morphAttributes.normal=u),r&&(i.morphAttributes.color=d),i.morphTargetsRelative=!0,i})}function ES(i,e){if(i.updateMorphTargets(),e.weights!==void 0)for(let t=0,n=e.weights.length;t<n;t++)i.morphTargetInfluences[t]=e.weights[t];if(e.extras&&Array.isArray(e.extras.targetNames)){let t=e.extras.targetNames;if(i.morphTargetInfluences.length===t.length){i.morphTargetDictionary={};for(let n=0,s=t.length;n<s;n++)i.morphTargetDictionary[t[n]]=n}else console.warn("THREE.GLTFLoader: Invalid extras.targetNames length. Ignoring names.")}}function AS(i){let e,t=i.extensions&&i.extensions[ht.KHR_DRACO_MESH_COMPRESSION];if(t?e="draco:"+t.bufferView+":"+t.indices+":"+Vd(t.attributes):e=i.indices+":"+Vd(i.attributes)+":"+i.mode,i.targets!==void 0)for(let n=0,s=i.targets.length;n<s;n++)e+=":"+Vd(i.targets[n]);return e}function Vd(i){let e="",t=Object.keys(i).sort();for(let n=0,s=t.length;n<s;n++)e+=t[n]+":"+i[t[n]]+";";return e}function mf(i){switch(i){case Int8Array:return 1/127;case Uint8Array:return 1/255;case Int16Array:return 1/32767;case Uint16Array:return 1/65535;default:throw new Error("THREE.GLTFLoader: Unsupported normalized accessor component type.")}}function RS(i){return i.search(/\.jpe?g($|\?)/i)>0||i.search(/^data\:image\/jpeg/)===0?"image/jpeg":i.search(/\.webp($|\?)/i)>0||i.search(/^data\:image\/webp/)===0?"image/webp":i.search(/\.ktx2($|\?)/i)>0||i.search(/^data\:image\/ktx2/)===0?"image/ktx2":"image/png"}var CS=new Ge,gf=class{constructor(e={},t={}){this.json=e,this.extensions={},this.plugins={},this.options=t,this.cache=new MS,this.associations=new Map,this.primitiveCache={},this.nodeCache={},this.meshCache={refs:{},uses:{}},this.cameraCache={refs:{},uses:{}},this.lightCache={refs:{},uses:{}},this.sourceCache={},this.textureCache={},this.nodeNamesUsed=new Map;let n=!1,s=-1,r=!1,o=-1;if(typeof navigator<"u"&&typeof navigator.userAgent<"u"){let l=navigator.userAgent;n=/^((?!chrome|android).)*safari/i.test(l)===!0;let a=l.match(/Version\/(\d+)/);s=n&&a?parseInt(a[1],10):-1,r=l.indexOf("Firefox")>-1,o=r?l.match(/Firefox\/([0-9]+)\./)[1]:-1}typeof createImageBitmap>"u"||n&&s<17||r&&o<98?(this.textureLoader=new sr(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)):(this.textureLoader=new Ra(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)),this.textureLoader.setCrossOrigin(this.options.crossOrigin),this.textureLoader.setWithCredentials(this.options.withCredentials),this.textureLoader.setRequestHeader(this.options.requestHeader),this.fileLoader=new no(this.options.manager),this.fileLoader.setPriority(this.options.priority),this.fileLoader.setCache(this.options.cache),this.fileLoader.setResponseType("arraybuffer"),(this.options.withCredentials||this.options.crossOrigin==="use-credentials")&&this.fileLoader.setWithCredentials(!0)}setExtensions(e){this.extensions=e}setPlugins(e){this.plugins=e}parse(e,t){let n=this,s=this.json,r=this.extensions;this.cache.removeAll(),this.nodeCache={},this._invokeAll(function(o){return o._markDefs&&o._markDefs()}),Promise.all(this._invokeAll(function(o){return o.beforeRoot&&o.beforeRoot()})).then(function(){return Promise.all([n.getDependencies("scene"),n.getDependencies("animation"),n.getDependencies("camera")])}).then(function(o){let l={scene:o[0][s.scene||0],scenes:o[0],animations:o[1],cameras:o[2],asset:s.asset,parser:n,userData:{}};return hr(r,l,s),Vi(l,s),Promise.all(n._invokeAll(function(a){return a.afterRoot&&a.afterRoot(l)})).then(function(){for(let a of l.scenes)a.updateMatrixWorld();e(l)})}).catch(t)}_markDefs(){let e=this.json.nodes||[],t=this.json.skins||[],n=this.json.meshes||[];for(let s=0,r=t.length;s<r;s++){let o=t[s].joints;for(let l=0,a=o.length;l<a;l++)e[o[l]].isBone=!0}for(let s=0,r=e.length;s<r;s++){let o=e[s];o.mesh!==void 0&&(this._addNodeRef(this.meshCache,o.mesh),o.skin!==void 0&&(n[o.mesh].isSkinnedMesh=!0)),o.camera!==void 0&&this._addNodeRef(this.cameraCache,o.camera)}}_addNodeRef(e,t){t!==void 0&&(e.refs[t]===void 0&&(e.refs[t]=e.uses[t]=0),e.refs[t]++)}_getNodeRef(e,t,n){if(e.refs[t]<=1)return n;let s=n.clone(),r=(o,l)=>{let a=this.associations.get(o);a!=null&&this.associations.set(l,a);for(let[c,h]of o.children.entries())r(h,l.children[c])};return r(n,s),s.name+="_instance_"+e.uses[t]++,s}_invokeOne(e){let t=Object.values(this.plugins);t.push(this);for(let n=0;n<t.length;n++){let s=e(t[n]);if(s)return s}return null}_invokeAll(e){let t=Object.values(this.plugins);t.unshift(this);let n=[];for(let s=0;s<t.length;s++){let r=e(t[s]);r&&n.push(r)}return n}getDependency(e,t){let n=e+":"+t,s=this.cache.get(n);if(!s){switch(e){case"scene":s=this.loadScene(t);break;case"node":s=this._invokeOne(function(r){return r.loadNode&&r.loadNode(t)});break;case"mesh":s=this._invokeOne(function(r){return r.loadMesh&&r.loadMesh(t)});break;case"accessor":s=this.loadAccessor(t);break;case"bufferView":s=this._invokeOne(function(r){return r.loadBufferView&&r.loadBufferView(t)});break;case"buffer":s=this.loadBuffer(t);break;case"material":s=this._invokeOne(function(r){return r.loadMaterial&&r.loadMaterial(t)});break;case"texture":s=this._invokeOne(function(r){return r.loadTexture&&r.loadTexture(t)});break;case"skin":s=this.loadSkin(t);break;case"animation":s=this._invokeOne(function(r){return r.loadAnimation&&r.loadAnimation(t)});break;case"camera":s=this.loadCamera(t);break;default:if(s=this._invokeOne(function(r){return r!=this&&r.getDependency&&r.getDependency(e,t)}),!s)throw new Error("Unknown type: "+e);break}this.cache.add(n,s)}return s}getDependencies(e){let t=this.cache.get(e);if(!t){let n=this,s=this.json[e+(e==="mesh"?"es":"s")]||[];t=Promise.all(s.map(function(r,o){return n.getDependency(e,o)})),this.cache.add(e,t)}return t}loadBuffer(e){let t=this.json.buffers[e],n=this.fileLoader;if(t.type&&t.type!=="arraybuffer")throw new Error("THREE.GLTFLoader: "+t.type+" buffer type is not supported.");if(t.uri===void 0&&e===0)return Promise.resolve(this.extensions[ht.KHR_BINARY_GLTF].body);let s=this.options;return new Promise(function(r,o){n.load(os.resolveURL(t.uri,s.path),r,void 0,function(){o(new Error('THREE.GLTFLoader: Failed to load buffer "'+t.uri+'".'))})})}loadBufferView(e){let t=this.json.bufferViews[e];return this.getDependency("buffer",t.buffer).then(function(n){let s=t.byteLength||0,r=t.byteOffset||0;return n.slice(r,r+s)})}loadAccessor(e){let t=this,n=this.json,s=this.json.accessors[e];if(s.bufferView===void 0&&s.sparse===void 0){let o=Hd[s.type],l=xo[s.componentType],a=s.normalized===!0,c=new l(s.count*o);return Promise.resolve(new kt(c,o,a))}let r=[];return s.bufferView!==void 0?r.push(this.getDependency("bufferView",s.bufferView)):r.push(null),s.sparse!==void 0&&(r.push(this.getDependency("bufferView",s.sparse.indices.bufferView)),r.push(this.getDependency("bufferView",s.sparse.values.bufferView))),Promise.all(r).then(function(o){let l=o[0],a=Hd[s.type],c=xo[s.componentType],h=c.BYTES_PER_ELEMENT,u=h*a,d=s.byteOffset||0,f=s.bufferView!==void 0?n.bufferViews[s.bufferView].byteStride:void 0,p=s.normalized===!0,_,m;if(f&&f!==u){let g=Math.floor(d/f),y="InterleavedBuffer:"+s.bufferView+":"+s.componentType+":"+g+":"+s.count,T=t.cache.get(y);T||(_=new c(l,g*f,s.count*f/h),T=new Xr(_,f/h),t.cache.add(y,T)),m=new qr(T,a,d%f/h,p)}else l===null?_=new c(s.count*a):_=new c(l,d,s.count*a),m=new kt(_,a,p);if(s.sparse!==void 0){let g=Hd.SCALAR,y=xo[s.sparse.indices.componentType],T=s.sparse.indices.byteOffset||0,M=s.sparse.values.byteOffset||0,S=new y(o[1],T,s.sparse.count*g),b=new c(o[2],M,s.sparse.count*a);l!==null&&(m=new kt(m.array.slice(),m.itemSize,m.normalized)),m.normalized=!1;for(let x=0,w=S.length;x<w;x++){let L=S[x];if(m.setX(L,b[x*a]),a>=2&&m.setY(L,b[x*a+1]),a>=3&&m.setZ(L,b[x*a+2]),a>=4&&m.setW(L,b[x*a+3]),a>=5)throw new Error("THREE.GLTFLoader: Unsupported itemSize in sparse BufferAttribute.")}m.normalized=p}return m})}loadTexture(e){let t=this.json,n=this.options,r=t.textures[e].source,o=t.images[r],l=this.textureLoader;if(o.uri){let a=n.manager.getHandler(o.uri);a!==null&&(l=a)}return this.loadTextureImage(e,r,l)}loadTextureImage(e,t,n){let s=this,r=this.json,o=r.textures[e],l=r.images[t],a=(l.uri||l.bufferView)+":"+o.sampler;if(this.textureCache[a])return this.textureCache[a];let c=this.loadImageSource(t,n).then(function(h){h.flipY=!1,h.name=o.name||l.name||"",h.name===""&&typeof l.uri=="string"&&l.uri.startsWith("data:image/")===!1&&(h.name=l.uri);let d=(r.samplers||{})[o.sampler]||{};return h.magFilter=l0[d.magFilter]||Yt,h.minFilter=l0[d.minFilter]||Bi,h.wrapS=c0[d.wrapS]||Ms,h.wrapT=c0[d.wrapT]||Ms,h.generateMipmaps=!h.isCompressedTexture&&h.minFilter!==Pt&&h.minFilter!==Yt,s.associations.set(h,{textures:e}),h}).catch(function(){return null});return this.textureCache[a]=c,c}loadImageSource(e,t){let n=this,s=this.json,r=this.options;if(this.sourceCache[e]!==void 0)return this.sourceCache[e].then(d=>d.clone());let o=s.images[e],l=self.URL||self.webkitURL,a=o.uri||"",c=!1,h;if(t.isKTX2Loader===!0&&o.bufferView!==void 0)h=n.getDependency("bufferView",o.bufferView).then(function(d){return new Promise(function(f,p){t.parse(d,f,p)})});else{if(o.bufferView!==void 0)a=n.getDependency("bufferView",o.bufferView).then(function(d){c=!0;let f=new Blob([d],{type:o.mimeType});return a=l.createObjectURL(f),a});else if(o.uri===void 0)throw new Error("THREE.GLTFLoader: Image "+e+" is missing URI and bufferView");h=Promise.resolve(a).then(function(d){return new Promise(function(f,p){let _=f;t.isImageBitmapLoader===!0&&(_=function(m){let g=new on(m);g.needsUpdate=!0,f(g)}),t.load(os.resolveURL(d,r.path),_,void 0,p)})})}let u=h.then(function(d){return c===!0&&l.revokeObjectURL(a),Vi(d,o),d.userData.mimeType=o.mimeType||RS(o.uri),d}).catch(function(d){throw console.error("THREE.GLTFLoader: Couldn't load texture",a),d});return this.sourceCache[e]=u,u}assignTexture(e,t,n,s){let r=this;return this.getDependency("texture",n.index).then(function(o){if(!o)return null;if(n.texCoord!==void 0&&n.texCoord>0&&(o=o.clone(),o.channel=n.texCoord),r.extensions[ht.KHR_TEXTURE_TRANSFORM]){let l=n.extensions!==void 0?n.extensions[ht.KHR_TEXTURE_TRANSFORM]:void 0;if(l){let a=r.associations.get(o);o=r.extensions[ht.KHR_TEXTURE_TRANSFORM].extendTexture(o,l),r.associations.set(o,a)}}return s!==void 0&&(o.colorSpace=s),e[t]=o,o})}assignFinalMaterial(e){let t=e.geometry,n=e.material,s=t.attributes.tangent===void 0,r=t.attributes.color!==void 0,o=t.attributes.normal===void 0;if(e.isPoints){let l="PointsMaterial:"+n.uuid,a=this.cache.get(l);a||(a=new Zr,Un.prototype.copy.call(a,n),a.color.copy(n.color),a.map=n.map,a.sizeAttenuation=!1,this.cache.add(l,a)),n=a}else if(e.isLine){let l="LineBasicMaterial:"+n.uuid,a=this.cache.get(l);a||(a=new $r,Un.prototype.copy.call(a,n),a.color.copy(n.color),a.map=n.map,this.cache.add(l,a)),n=a}if(s||r||o){let l="ClonedMaterial:"+n.uuid+":";s&&(l+="derivative-tangents:"),r&&(l+="vertex-colors:"),o&&(l+="flat-shading:");let a=this.cache.get(l);a||(a=n.clone(),r&&(a.vertexColors=!0),o&&(a.flatShading=!0),s&&(a.normalScale&&(a.normalScale.y*=-1),a.clearcoatNormalScale&&(a.clearcoatNormalScale.y*=-1)),this.cache.add(l,a),this.associations.set(a,this.associations.get(n))),n=a}e.material=n}getMaterialType(){return ir}loadMaterial(e){let t=this,n=this.json,s=this.extensions,r=n.materials[e],o,l={},a=r.extensions||{},c=[];if(a[ht.KHR_MATERIALS_UNLIT]){let u=s[ht.KHR_MATERIALS_UNLIT];o=u.getMaterialType(),c.push(u.extendParams(l,r,t))}else{let u=r.pbrMetallicRoughness||{};if(l.color=new Oe(1,1,1),l.opacity=1,Array.isArray(u.baseColorFactor)){let d=u.baseColorFactor;l.color.setRGB(d[0],d[1],d[2],fn),l.opacity=d[3]}u.baseColorTexture!==void 0&&c.push(t.assignTexture(l,"map",u.baseColorTexture,rn)),l.metalness=u.metallicFactor!==void 0?u.metallicFactor:1,l.roughness=u.roughnessFactor!==void 0?u.roughnessFactor:1,u.metallicRoughnessTexture!==void 0&&(c.push(t.assignTexture(l,"metalnessMap",u.metallicRoughnessTexture)),c.push(t.assignTexture(l,"roughnessMap",u.metallicRoughnessTexture))),o=this._invokeOne(function(d){return d.getMaterialType&&d.getMaterialType(e)}),c.push(Promise.all(this._invokeAll(function(d){return d.extendMaterialParams&&d.extendMaterialParams(e,l)})))}r.doubleSided===!0&&(l.side=an);let h=r.alphaMode||Gd.OPAQUE;if(h===Gd.BLEND?(l.transparent=!0,l.depthWrite=!1):(l.transparent=!1,h===Gd.MASK&&(l.alphaTest=r.alphaCutoff!==void 0?r.alphaCutoff:.5)),r.normalTexture!==void 0&&o!==Pi&&(c.push(t.assignTexture(l,"normalMap",r.normalTexture)),l.normalScale=new ne(1,1),r.normalTexture.scale!==void 0)){let u=r.normalTexture.scale;l.normalScale.set(u,u)}if(r.occlusionTexture!==void 0&&o!==Pi&&(c.push(t.assignTexture(l,"aoMap",r.occlusionTexture)),r.occlusionTexture.strength!==void 0&&(l.aoMapIntensity=r.occlusionTexture.strength)),r.emissiveFactor!==void 0&&o!==Pi){let u=r.emissiveFactor;l.emissive=new Oe().setRGB(u[0],u[1],u[2],fn)}return r.emissiveTexture!==void 0&&o!==Pi&&c.push(t.assignTexture(l,"emissiveMap",r.emissiveTexture,rn)),Promise.all(c).then(function(){let u=new o(l);return r.name&&(u.name=r.name),Vi(u,r),t.associations.set(u,{materials:e}),r.extensions&&hr(s,u,r),u})}createUniqueName(e){let t=Ut.sanitizeNodeName(e||"");if(this.nodeNamesUsed.has(t)){let n=this.nodeNamesUsed.get(t)+1;return this.nodeNamesUsed.set(t,n),t+"_"+n}else return this.nodeNamesUsed.set(t,0),t}loadGeometries(e){let t=this,n=this.extensions,s=this.primitiveCache;function r(l){return n[ht.KHR_DRACO_MESH_COMPRESSION].decodePrimitive(l,t).then(function(a){return h0(a,l,t)})}let o=[];for(let l=0,a=e.length;l<a;l++){let c=e[l],h=AS(c),u=s[h];if(u)o.push(u.promise);else{let d;c.extensions&&c.extensions[ht.KHR_DRACO_MESH_COMPRESSION]?d=r(c):d=h0(new Lt,c,t),c.mode===ni.TRIANGLE_STRIP?d=d.then(f=>zd(f,Va)):c.mode===ni.TRIANGLE_FAN&&(d=d.then(f=>zd(f,uo))),s[h]={primitive:c,promise:d},o.push(d)}}return Promise.all(o)}loadMesh(e){let t=this,n=this.json,s=this.extensions,r=n.meshes[e],o=r.primitives,l=[];for(let a=0,c=o.length;a<c;a++){let h=o[a].material===void 0?wS(this.cache):this.getDependency("material",o[a].material);l.push(h)}return l.push(t.loadGeometries(o)),Promise.all(l).then(async function(a){let c=a.slice(0,a.length-1),h=a[a.length-1],u=[];for(let f=0,p=h.length;f<p;f++){let _=h[f],m=o[f],g,y=c[f];if(m.mode===ni.TRIANGLES||m.mode===ni.TRIANGLE_STRIP||m.mode===ni.TRIANGLE_FAN||m.mode===void 0){let T=r.isSkinnedMesh===!0,M=_.hasAttribute("skinIndex")&&_.hasAttribute("skinWeight");T&&M===!1&&console.warn("THREE.GLTFLoader: Missing skinIndex or skinWeight attributes. Skinning disabled."),g=T&&M?new ia(_,y):new tt(_,y),g.isSkinnedMesh===!0&&g.normalizeSkinWeights()}else if(m.mode===ni.LINES)g=new ra(_,y);else if(m.mode===ni.LINE_STRIP)g=new Zs(_,y);else if(m.mode===ni.LINE_LOOP)g=new oa(_,y);else if(m.mode===ni.POINTS)g=new Js(_,y);else throw new Error("THREE.GLTFLoader: Primitive mode unsupported: "+m.mode);Object.keys(g.geometry.morphAttributes).length>0&&ES(g,r),g.name=t.createUniqueName(r.name||"mesh_"+e),Vi(g,r),m.extensions&&hr(s,g,m),t.assignFinalMaterial(g),u.push(g)}for(let f=0,p=u.length;f<p;f++)t.associations.set(u[f],{meshes:e,primitives:f});if(u.length===1)return r.extensions&&hr(s,u[0],r),u[0];let d=new Ft;r.extensions&&hr(s,d,r),t.associations.set(d,{meshes:e});for(let f=0,p=u.length;f<p;f++)d.add(u[f]);return d})}loadCamera(e){let t,n=this.json.cameras[e],s=n[n.type];if(!s){console.warn("THREE.GLTFLoader: Missing camera parameters.");return}return n.type==="perspective"?t=new en(dh.radToDeg(s.yfov),s.aspectRatio||1,s.znear||1,s.zfar||2e6):n.type==="orthographic"&&(t=new rs(-s.xmag,s.xmag,s.ymag,-s.ymag,s.znear,s.zfar)),n.name&&(t.name=this.createUniqueName(n.name)),Vi(t,n),Promise.resolve(t)}loadSkin(e){let t=this.json.skins[e],n=[];for(let s=0,r=t.joints.length;s<r;s++)n.push(this._loadNodeShallow(t.joints[s]));return t.inverseBindMatrices!==void 0?n.push(this.getDependency("accessor",t.inverseBindMatrices)):n.push(null),Promise.all(n).then(function(s){let r=s.pop(),o=s,l=[],a=[];for(let c=0,h=o.length;c<h;c++){let u=o[c];if(u){l.push(u);let d=new Ge;r!==null&&d.fromArray(r.array,c*16),a.push(d)}else console.warn('THREE.GLTFLoader: Joint "%s" could not be found.',t.joints[c])}return new sa(l,a)})}loadAnimation(e){let t=this.json,n=this,s=t.animations[e],r=s.name?s.name:"animation_"+e,o=[],l=[],a=[],c=[],h=[];for(let u=0,d=s.channels.length;u<d;u++){let f=s.channels[u],p=s.samplers[f.sampler],_=f.target,m=_.node,g=s.parameters!==void 0?s.parameters[p.input]:p.input,y=s.parameters!==void 0?s.parameters[p.output]:p.output;_.node!==void 0&&(o.push(this.getDependency("node",m)),l.push(this.getDependency("accessor",g)),a.push(this.getDependency("accessor",y)),c.push(p),h.push(_))}return Promise.all([Promise.all(o),Promise.all(l),Promise.all(a),Promise.all(c),Promise.all(h)]).then(function(u){let d=u[0],f=u[1],p=u[2],_=u[3],m=u[4],g=[];for(let T=0,M=d.length;T<M;T++){let S=d[T],b=f[T],x=p[T],w=_[T],L=m[T];if(S===void 0)continue;S.updateMatrix&&S.updateMatrix();let C=n._createAnimationTracks(S,b,x,w,L);if(C)for(let U=0;U<C.length;U++)g.push(C[U])}let y=new Sa(r,void 0,g);return Vi(y,s),y})}createNodeMesh(e){let t=this.json,n=this,s=t.nodes[e];return s.mesh===void 0?null:n.getDependency("mesh",s.mesh).then(function(r){let o=n._getNodeRef(n.meshCache,s.mesh,r);return s.weights!==void 0&&o.traverse(function(l){if(l.isMesh)for(let a=0,c=s.weights.length;a<c;a++)l.morphTargetInfluences[a]=s.weights[a]}),o})}loadNode(e){let t=this.json,n=this,s=t.nodes[e],r=n._loadNodeShallow(e),o=[],l=s.children||[];for(let c=0,h=l.length;c<h;c++)o.push(n.getDependency("node",l[c]));let a=s.skin===void 0?Promise.resolve(null):n.getDependency("skin",s.skin);return Promise.all([r,Promise.all(o),a]).then(function(c){let h=c[0],u=c[1],d=c[2];d!==null&&h.traverse(function(f){f.isSkinnedMesh&&f.bind(d,CS)});for(let f=0,p=u.length;f<p;f++)h.add(u[f]);if(h.userData.pivot!==void 0&&u.length>0){let f=h.userData.pivot,p=u[0];h.pivot=new N().fromArray(f),h.position.x-=f[0],h.position.y-=f[1],h.position.z-=f[2],p.position.set(0,0,0),delete h.userData.pivot}return h})}_loadNodeShallow(e){let t=this.json,n=this.extensions,s=this;if(this.nodeCache[e]!==void 0)return this.nodeCache[e];let r=t.nodes[e],o=r.name?s.createUniqueName(r.name):"",l=[],a=s._invokeOne(function(c){return c.createNodeMesh&&c.createNodeMesh(e)});return a&&l.push(a),r.camera!==void 0&&l.push(s.getDependency("camera",r.camera).then(function(c){return s._getNodeRef(s.cameraCache,r.camera,c)})),s._invokeAll(function(c){return c.createNodeAttachment&&c.createNodeAttachment(e)}).forEach(function(c){l.push(c)}),this.nodeCache[e]=Promise.all(l).then(function(c){let h;if(r.isBone===!0?h=new Yr:c.length>1?h=new Ft:c.length===1?h=c[0]:h=new $t,h!==c[0])for(let u=0,d=c.length;u<d;u++)h.add(c[u]);if(r.name&&(h.userData.name=r.name,h.name=o),Vi(h,r),r.extensions&&hr(n,h,r),r.matrix!==void 0){let u=new Ge;u.fromArray(r.matrix),h.applyMatrix4(u)}else r.translation!==void 0&&h.position.fromArray(r.translation),r.rotation!==void 0&&h.quaternion.fromArray(r.rotation),r.scale!==void 0&&h.scale.fromArray(r.scale);if(!s.associations.has(h))s.associations.set(h,{});else if(r.mesh!==void 0&&s.meshCache.refs[r.mesh]>1){let u=s.associations.get(h);s.associations.set(h,{...u})}return s.associations.get(h).nodes=e,h}),this.nodeCache[e]}loadScene(e){let t=this.extensions,n=this.json.scenes[e],s=this,r=new Ft;n.name&&(r.name=s.createUniqueName(n.name)),Vi(r,n),n.extensions&&hr(t,r,n);let o=n.nodes||[],l=[];for(let a=0,c=o.length;a<c;a++)l.push(s.getDependency("node",o[a]));return Promise.all(l).then(function(a){for(let h=0,u=a.length;h<u;h++){let d=a[h];d.parent!==null?r.add(r0(d)):r.add(d)}let c=h=>{let u=new Map;for(let[d,f]of s.associations)(d instanceof Un||d instanceof on)&&u.set(d,f);return h.traverse(d=>{let f=s.associations.get(d);f!=null&&u.set(d,f)}),u};return s.associations=c(r),r})}_createAnimationTracks(e,t,n,s,r){let o=[],l=e.name?e.name:e.uuid,a=[];function c(f){f.morphTargetInfluences&&a.push(f.name?f.name:f.uuid)}As[r.path]===As.weights?(c(e),e.isGroup&&e.children.forEach(c)):a.push(l);let h;switch(As[r.path]){case As.weights:h=ns;break;case As.rotation:h=is;break;case As.translation:case As.scale:h=ws;break;default:n.itemSize===1?h=ns:h=ws;break}let u=s.interpolation!==void 0?SS[s.interpolation]:Xs,d=this._getArrayFromAccessor(n);for(let f=0,p=a.length;f<p;f++){let _=new h(a[f]+"."+As[r.path],t.array,d,u);s.interpolation==="CUBICSPLINE"&&this._createCubicSplineTrackInterpolant(_),o.push(_)}return o}_getArrayFromAccessor(e){let t=e.array;if(e.normalized){let n=mf(t.constructor),s=new Float32Array(t.length);for(let r=0,o=t.length;r<o;r++)s[r]=t[r]*n;t=s}return t}_createCubicSplineTrackInterpolant(e){e.createInterpolant=function(n){let s=this instanceof is?ff:Sh;return new s(this.times,this.values,this.getValueSize()/3,n)},e.createInterpolant.isInterpolantFactoryMethodGLTFCubicSpline=!0}};function IS(i,e,t){let n=e.attributes,s=new Cn;if(n.POSITION!==void 0){let l=t.json.accessors[n.POSITION],a=l.min,c=l.max;if(a!==void 0&&c!==void 0){if(s.set(new N(a[0],a[1],a[2]),new N(c[0],c[1],c[2])),l.normalized){let h=mf(xo[l.componentType]);s.min.multiplyScalar(h),s.max.multiplyScalar(h)}}else{console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.");return}}else return;let r=e.targets;if(r!==void 0){let l=new N,a=new N;for(let c=0,h=r.length;c<h;c++){let u=r[c];if(u.POSITION!==void 0){let d=t.json.accessors[u.POSITION],f=d.min,p=d.max;if(f!==void 0&&p!==void 0){if(a.setX(Math.max(Math.abs(f[0]),Math.abs(p[0]))),a.setY(Math.max(Math.abs(f[1]),Math.abs(p[1]))),a.setZ(Math.max(Math.abs(f[2]),Math.abs(p[2]))),d.normalized){let _=mf(xo[d.componentType]);a.multiplyScalar(_)}l.max(a)}else console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.")}}s.expandByVector(l)}i.boundingBox=s;let o=new Sn;s.getCenter(o.center),o.radius=s.min.distanceTo(s.max)/2,i.boundingSphere=o}function h0(i,e,t){let n=e.attributes,s=[];function r(o,l){return t.getDependency("accessor",o).then(function(a){i.setAttribute(l,a)})}for(let o in n){let l=pf[o]||o.toLowerCase();l in i.attributes||s.push(r(n[o],l))}if(e.indices!==void 0&&!i.index){let o=t.getDependency("accessor",e.indices).then(function(l){i.setIndex(l)});s.push(o)}return ct.workingColorSpace!==fn&&"COLOR_0"in n&&console.warn(`THREE.GLTFLoader: Converting vertex colors from "srgb-linear" to "${ct.workingColorSpace}" not supported.`),Vi(i,e),IS(i,e,t),Promise.all(s).then(function(){return e.targets!==void 0?TS(i,e.targets,t):i})}var q=(i=0,e=0,t=0)=>new N(i,e,t),Ct=(i,e=0,t=1)=>Math.min(t,Math.max(e,i)),zn=(i,e,t)=>i+(e-i)*t,un=i=>(i=Ct(i),i*i*(3-2*i)),Se=(i=1,e)=>e===void 0?Math.random()*i:i+Math.random()*(e-i),Ah=i=>i[Math.floor(Math.random()*i.length)],We=(i,e,t,n)=>zn(i,e,1-Math.exp(-t*n)),Ke=i=>new Oe(i).convertLinearToSRGB(),Pn=Ke,rt={time:0,dt:0,quality:"high",lampsOff:1},mt=new Ys,Rt=new en(62,1.6,.06,160),Mt={},_o={},Kt,dr,xf,wh,yf,pt={uPaper:{value:Ke("#efe2c2")},uLampC:{value:Ke("#f6c96a")},uW:{value:new N(1,.3,0)},uFlick:{value:1},uPx:{value:6.4},uTime:{value:0},uLiveK:{value:1},uSun:{value:q(-.45,.62,.5)},uAmb:{value:.62},uKey:{value:.7},uL1:{value:new st(0,2,0,0)},uL2:{value:new st(0,2,0,0)},uL3:{value:new st(0,2,0,0)},uTone:{value:1},uAll:{value:0},uBreath:{value:0}},PS=`precision highp float; layout(location = 0) out vec4 oC; layout(location = 1) out vec4 oN;
uniform vec3 uPaper, uLampC, uW, uSun; uniform float uFlick, uPx, uTime, uLiveK, uAmb, uKey, uTone, uAll; uniform vec4 uL1, uL2, uL3;
float h1(float n){ return fract(sin(n * 91.345) * 47453.5453); }
float h3(vec3 p){ p = fract(p * .3183099 + .1); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3. - 2. * f); return mix(mix(mix(h3(i), h3(i + vec3(1,0,0)), f.x), mix(h3(i + vec3(0,1,0)), h3(i + vec3(1,1,0)), f.x), f.y), mix(mix(h3(i + vec3(0,0,1)), h3(i + vec3(1,0,1)), f.x), mix(h3(i + vec3(0,1,1)), h3(i + vec3(1,1,1)), f.x), f.y), f.z); }
// lines at whole numbers of f; as you come closer, new ones are born thin between them
float cut(float f, float w){ if (w <= .015) return 0.; float g = max(length(vec2(dFdx(f), dFdy(f))), 1e-5); float L = log2(1. / (g * uPx)), l0 = floor(L), k = L - l0; float F = exp2(l0), x = f * F, s = F * g;
 float a = abs(fract(x + .5) - .5) / s, b = abs(fract(x) - .5) / s, cov = w / s, k2 = smoothstep(.15, .95, k); float wa = cov / (1. + k2), wb = wa * k2; float fade = smoothstep(.9, .35, s);
 float r = max(clamp(wa * .5 - a + .5, 0., 1.), clamp(wb * .5 - b + .5, 0., 1.) * step(.02, wb)); return mix(w, r, fade); }
float hatch(vec3 p, vec3 n, float T, float id){ vec3 a = abs(n); float q = id * 6.2831; float wob = (n3(p * 1.7 + id * 31.) - .5) * .11 + (n3(p * 11.) - .5) * .016; float tilt = (h1(id * 7.1) - .5) * .55;
 float f1, f2; if (a.y > .74) { f1 = p.z + p.x * (.07 + tilt * .6); f2 = p.x * .8 + p.z * .42; } else { f1 = p.y + (p.x + p.z) * (.07 + tilt * .4); f2 = p.y * .7 + (p.x - p.z) * .7; }
 T *= uTone; float w1 = clamp(.93 - T * 1.16, 0., .88), w2 = clamp(.5 - T * 1.5, 0., .8); float i = max(cut(f1 + wob, w1), cut(f2 + wob, w2)); return T < .055 ? max(i, .97) : i; }
vec2 octa(vec3 n){ n /= abs(n.x) + abs(n.y) + abs(n.z); vec2 o = n.z >= 0. ? n.xy : (1. - abs(n.yx)) * vec2(n.x >= 0. ? 1. : -1., n.y >= 0. ? 1. : -1.); return o * .5 + .5; }
float lampAt(vec4 L, vec3 p, vec3 n){ vec3 d = L.xyz - p; float r2 = dot(d, d) + .15; return L.w * (.35 + .65 * max(0., dot(n, d) / sqrt(r2))) / r2; }
void lay(vec3 col, float i, vec3 n, float id){ oC = vec4(col, i); oN = vec4(octa(n), id, 1.); }
`,gn=i=>new Yn({glslVersion:fo,side:i.side??kn,vertexShader:i.v,fragmentShader:PS+i.f,uniforms:{...pt,...i.u||{}},...i.p||{}}),g0={transparent:!0,depthWrite:!1,blending:Ia,blendEquation:Fi,blendSrc:La,blendDst:Na,blendSrcAlpha:Pa,blendDstAlpha:ar},LS={transparent:!0,depthWrite:!1,blending:Ia,blendEquation:Fi,blendSrc:Pa,blendDst:ar,blendSrcAlpha:ar,blendDstAlpha:ar,polygonOffset:!0,polygonOffsetFactor:-2,polygonOffsetUnits:-2},Cs=`out vec2 vU; out vec3 vP, vN, vW; flat out float vI; uniform float uId; void main(){ mat4 M = modelMatrix; float k = 0.;
#ifdef USE_INSTANCING
 M = modelMatrix * instanceMatrix; k = float(gl_InstanceID);
#endif
 vU = uv; vec4 w = M * vec4(position, 1.); vW = w.xyz; vN = normalize(mat3(M) * normal); float s = length(M[0].xyz); vP = position * s; vI = fract(uId + dot(M[3].xyz, vec3(.137, .271, .193)) + k * .377); gl_Position = projectionMatrix * viewMatrix * w; }`,NS=`in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform sampler2D map; uniform float hasMap, live, bri, flatK; uniform vec3 color; uniform float sway;
void main(){ vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; vec3 c = hasMap > .5 ? texture(map, vU).rgb * color : color; float lum = dot(c, vec3(.3, .58, .12));
 float sun = max(0., dot(n, normalize(uSun))), L = uAmb * (.62 + .38 * n.y) + uKey * sun; float la = (lampAt(uL1, vW, n) + lampAt(uL2, vW, n) + lampAt(uL3, vW, n)) * uFlick; float lk = clamp(la * 1.1, 0., 1.);
 float T = clamp(L + la * .9, 0., 1.35); T = pow(T, .7) * (.32 + .86 * pow(lum, .8)); T = clamp((T - .12) / .7, 0., 1.4) * bri * smoothstep(.05, .2, lum); T = mix(T, 1.2, flatK);
 vec3 pap = mix(uPaper, uLampC, lk); vec3 lc = c * mix(.82, 1.12, clamp(T, 0., 1.)); lc = mix(vec3(dot(lc, vec3(.33))), lc, 1.22) * uLiveK; float lv = max(live, uAll * .8); 
 lay(mix(pap, clamp(lc, 0., 1.6), lv), hatch(vP, n, mix(T, max(T * 1.25, .3), lv), vI) * mix(1., .6, lv), n, vI); }`,$a=0;function _i(i={}){return gn({v:Cs,f:NS,side:i.double?an:kn,u:{map:{value:i.map||null},hasMap:{value:i.map?1:0},live:{value:+(i.live??0)},color:{value:i.color?Ke(i.color):new Oe(1,1,1)},bri:{value:i.bri??1},flatK:{value:i.flat?1:0},uId:{value:($a+=.618)%1},sway:{value:0}}})}function Is(i,e=1){let t=gn({v:Cs,f:"in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform vec3 color; void main(){ lay(color, 0., normalize(vN), vI); }",u:{color:{value:Ke(i).multiplyScalar(e)},uId:{value:($a+=.618)%1}}});return t.color=t.uniforms.color.value,t}function Rh(i,e=.5,t=null){let n=gn({v:Cs,f:"in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform vec3 color; uniform float op, ht; uniform sampler2D tx; void main(){ float a = op; if (ht > .5) a *= texture(tx, vU).a; oC = vec4(color, a); oN = vec4(0.); }",p:g0,side:an,u:{color:{value:Ke(i)},op:{value:e},tx:{value:t},ht:{value:t?1:0},uId:{value:0}}});return Object.defineProperty(n,"opacity2",{get:()=>n.uniforms.op.value,set:s=>n.uniforms.op.value=s}),n.color=n.uniforms.color.value,n}var DS="in vec4 aN; in vec4 aC; out vec2 vU; out vec3 vP, vN; flat out float vI; flat out vec4 vC; void main(){ vU = uv; vec4 w = modelMatrix * vec4(position, 1.); vP = w.xyz; vN = aN.xyz / 127.; float id = aN.w < 0. ? aN.w + 256. : aN.w; vI = id / 255.; float q = floor(aC.w * 255. + .5); float lv = step(127.5, q); vC = vec4(aC.rgb, lv * 2. + (q - lv * 128.) / 127.); gl_Position = projectionMatrix * viewMatrix * w; }",US=`in vec2 vU; in vec3 vP, vN; flat in float vI; flat in vec4 vC; uniform sampler2D tDay, tLamps, tNight; uniform float uGain; float S(sampler2D t){ float c = texture(t, vU).r; return c * c * 4.; }
void main(){ vec3 n = normalize(vN); float lv = step(1.5, vC.w), lum = vC.w - lv * 2.; float d = S(tDay), l = S(tLamps) * uFlick, m = S(tNight); float ck = 0.; float h_ = lampAt(uL3, vP, n) * uFlick; if (abs(vI * 255. - 113.) < .5) { float st = n3(vP * .8) * .6 + n3(vP * 2.7) * .4; lum *= mix(.62, 1., smoothstep(.3, .62, st)); float cr = abs(n3(vP * vec3(1.5, .9, 1.5) + 4.) - .5); float cw = cr / max(fwidth(cr), 1e-4); ck = (1. - smoothstep(.45, 1.25, cw)) * smoothstep(.52, .6, n3(vP * .45 + 9.)); } float L = d * uW.x + l * uW.y + m * uW.z + h_ * .55; 
 float T = pow(clamp(L * 1.05 * uGain, 0., 1.6), .74) * (.27 + .92 * pow(lum, 1.1)); T = clamp((T - .07) / .74, 0., 1.5); float lk = clamp(l * uW.y * 1.7 + h_ * 1.1, 0., 1.); lk = lk * lk * (3. - 2. * lk);
 vec3 pap = mix(uPaper, uLampC, lk * .85); vec3 lc = vC.rgb * mix(.85, 1.15, clamp(T, 0., 1.)); lc = (dot(lc, vec3(.33)) + (lc - dot(lc, vec3(.33))) * 1.35) * uLiveK;
 lv = max(lv, uAll * .85); lay(mix(pap, lc, lv), max(ck * .9, hatch(vP, n, T, vI)) * mix(1., .55, lv), n, vI); }`,x0=new sr,Th=()=>window.__BASE||"./",OS=async i=>{let e=await x0.loadAsync(Th()+i);return e.flipY=!1,e.anisotropy=8,e.colorSpace=$n,e.format=ho,e.internalFormat="R8",e.unpackAlignment=1,e};async function Mf(i){let[e,t,n,s,r]=await Promise.all([fetch(Th()+`sets/${i}.json`).then(S=>S.json()),fetch(Th()+`sets/${i}.bin`).then(S=>S.arrayBuffer()),...["day","lamps","night"].map(S=>OS(`sets/${i}_${S}.webp`))]),o=e.n,l=o*6+(o%2?2:0),a=new Uint16Array(t,0,o*3),c=new Uint16Array(t,l,o*2);l+=o*4;let h=new Int8Array(t,l,o*4);l+=o*4;let u=new Uint8Array(t,l,o*4);l+=o*4;let d=new Uint32Array(t,l,e.t),f=new Lt;f.setAttribute("position",new kt(a,3,!0)),f.setAttribute("uv",new kt(c,2,!0)),f.setAttribute("aN",new kt(h,4)),f.setAttribute("aC",new kt(u,4,!0)),f.setIndex(new kt(d,1));let p=gn({v:DS,f:US,u:{tDay:{value:n},tLamps:{value:s},tNight:{value:r},uGain:{value:1}}}),_=new tt(f,p),m=q(...e.lo),g=q(...e.hi);_.scale.copy(g).sub(m),_.position.copy(m),f.boundingSphere=new Sn(q(.5,.5,.5),.9);let y=new Ft;y.position.x=e.x,y.add(_),mt.add(y);let T=S=>S.every(b=>typeof b=="number"),M=S=>Array.isArray(S)?S.length===3&&T(S)?q(S[0]+e.x,S[2],-S[1]):S.length===2&&T(S)?q(S[0]+e.x,0,-S[1]):S.length===4&&T(S)?{x0:S[0]+e.x,x1:S[2]+e.x,z0:-S[3],z1:-S[1]}:S.map(M):S&&typeof S=="object"?Object.fromEntries(Object.entries(S).map(([b,x])=>[b,M(x)])):S;return Mt[i]={root:y,mesh:_,x:e.x,A:M(e.anchors)}}var FS=new Mh,d0=/^(plant|sprig|sprout|bee|bundle|moth)/;async function bf(i){let t=(await FS.loadAsync(Th()+`props/${i}.glb`)).scene;return t.traverse(n=>{if(n.isMesh){let s=n.material.map;s&&(s.colorSpace=$n,s.anisotropy=4);let r=!1;n.material=_i({map:s,live:d0.test(i)||r?1:0,double:d0.test(i),bri:i==="cauldron"?.5:i==="crow"?.8:1})}}),_o[i]=t,t}function It(i){let e=_o[i];if(!e)return console.warn("no model",i),new Ft;let t=e.clone(!0);return t.userData.model=i,t}function ls(i,e){return i.traverse(t=>{if(t.isMesh){let n=t.material.uniforms;t.material=_i({});for(let s of["map","hasMap","live","color","bri"])t.material.uniforms[s].value=n[s].value;t.material.side=an,e(t.material.uniforms)}}),i}var kS=()=>gn({v:Cs,f:"in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform float k; void main(){ float r = length(vU - .5) * 2.; float w = smoothstep(1., .25, r) * .8 * k; oC = vec4(0., 0., 0., cut(vW.z + vW.x * .1 + (n3(vW * 1.7) - .5) * .1, w)); oN = vec4(0.); }",p:LS,u:{uId:{value:0},k:{value:1}}}),vf;function BS(i=.6,e=1){vf=vf||kS();let t=new tt(new On(2*i,1.8*i),vf);return t.rotation.x=-Math.PI/2,t.position.y=.02,t.renderOrder=1,t}function Mi(i,e=1,t=1){let n=gn({v:"out vec2 vU; void main(){ vU = uv; vec4 p = modelViewMatrix * vec4(0., 0., 0., 1.); p.xy += position.xy * length(modelMatrix[0].xyz); gl_Position = projectionMatrix * p; }",f:"in vec2 vU; uniform vec3 color; uniform float op; void main(){ float r = length(vU - .5) * 2.; float a = pow(max(0., 1. - r), 1.5); oC = vec4(color, a * op); oN = vec4(0.); }",p:g0,u:{color:{value:Ke(i)},op:{value:.55*t}}}),s=new tt(new On(1,1),n);return s.scale.setScalar(e),s.frustumCulled=!1,s.renderOrder=4,n.color=n.uniforms.color.value,Object.defineProperty(n,"opacity2",{get:()=>n.uniforms.op.value,set:r=>n.uniforms.op.value=r}),s}function Sf(i="#ffcf70",e=.5){let t=new tt(new ya(e*.78,e,48),Rh(i,.9));return t.rotation.x=-Math.PI/2,t.position.y=.03,t.renderOrder=2,t}var zS=[];function Za(i=.3,e=1){let t=gn({side:an,v:"out vec2 vU; void main(){ vU = uv; vec4 p = modelViewMatrix * vec4(0., 0., 0., 1.); p.xy += vec2(position.x * length(modelMatrix[0].xyz), position.y * length(modelMatrix[1].xyz)); gl_Position = projectionMatrix * p; }",f:"in vec2 vU; uniform float s; void main(){ float t = floor(uTime * 11.) / 11.; vec2 p = vec2((vU.x - .5) * 2., vU.y); float w = n3(vec3(p.x * 2. + s, p.y * 2.4 - t * 2.6, s)) - .5; p.x += w * p.y * 1.0; float r = abs(p.x) / (.62 * pow(max(1. - p.y, .001), .6) * smoothstep(-.05, .22, p.y) + .001); if (r > 1. || p.y > .97) discard; float q = r + p.y * .55; vec3 c = q < .42 ? vec3(1.25, 1.12, .62) : q < .78 ? vec3(1.2, .78, .2) : vec3(1.08, .42, .12); lay(c, 0., vec3(0., 0., 1.), fract(s + .3)); }",u:{s:{value:Se(50)}}}),n=new On(1,1);n.translate(0,.5,0);let s=new tt(n,t);return s.scale.set(i*.6*e,i,i),zS.push(t),s}var Rs={uSkyT:{value:.8},uStars:{value:0},uDisc:{value:new st(-.4,.5,.45,.06)},uDiscC:{value:Ke("#f6c96a")},uHorizon:{value:Ke("#f4d9a0")},uTop:{value:Ke("#e9e0c8")}},HS=Rs,f0=[];function GS(){let i=7,e=()=>(i=i*16807%2147483647)/2147483647,t=[],n=[],s=[],r=(a,c,h)=>{let d=t.length/3;a.forEach((f,p)=>{let _=zn(c,h,p/(a.length-1)),m=q().subVectors(a[Math.min(p+1,a.length-1)],a[Math.max(p-1,0)]).normalize(),g=q(m.y,-m.x,.3).cross(m).normalize(),y=q().crossVectors(m,g);for(let T=0;T<5;T++){let M=T/5*6.2832,S=g.clone().multiplyScalar(Math.cos(M)).addScaledVector(y,Math.sin(M));s.push(S.x,S.y,S.z),t.push(f.x+S.x*_,f.y+S.y*_,f.z+S.z*_)}});for(let f=0;f<a.length-1;f++)for(let p=0;p<5;p++){let _=d+f*5+p,m=d+f*5+(p+1)%5;n.push(_,_+5,m,m,_+5,m+5)}},o=(a,c,h,u,d)=>{let f=[a.clone()],p=a.clone(),_=c.clone();for(let m=0;m<3;m++)_.add(q(e()-.5,(e()-.4)*.7,e()-.5).multiplyScalar(.9)).normalize(),p=p.clone().addScaledVector(_,h/3),f.push(p);if(r(f,u,u*.4),d)for(let m=0;m<2+(d>1);m++){let g=e()*6.28;o(f[1+Math.floor(e()*3)],_.clone().multiplyScalar(.5).add(q(Math.cos(g),e()*.8,Math.sin(g)).multiplyScalar(.8)).normalize(),h*.66,u*.5,d-1)}};r([q(0,0,0),q(.08,.5,0),q(-.06,1,.04),q(.03,1.5,0)],.17,.1);for(let a=0;a<4;a++){let c=a*1.6+e();o(q(.02,1.45-a*.16,0),q(Math.cos(c)*.8,.75,Math.sin(c)*.8),.95,.075,2)}let l=new Lt;return l.setAttribute("position",new Ze(t,3)),l.setAttribute("normal",new Ze(s,3)),l.setAttribute("uv",new kt(new Float32Array(t.length/3*2),2)),l.setIndex(n),l}function wf(){let i=new tt(new Di(80,48,32),gn({side:pn,p:{depthWrite:!1},u:Rs,v:"out vec3 vD; void main(){ vD = position; vec4 q = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = q.xyww; }",f:`in vec3 vD; uniform float uSkyT, uStars; uniform vec4 uDisc; uniform vec3 uDiscC, uHorizon, uTop; float fb(vec3 p){ return n3(p) * .5 + n3(p * 2.1 + 3.) * .27 + n3(p * 4.3) * .15 + n3(p * 8.7) * .08; }
    void main(){ vec3 d = normalize(vD); float y = asin(clamp(d.y, -1., 1.)); vec3 q = vec3(d.x * 2.6, d.y * 8., d.z * 2.6) + vec3(uTime * .004, 0., 0.); float cl = fb(q), c1 = smoothstep(.53, .56, cl) * smoothstep(-.02, .06, y); float under = smoothstep(.02, .10, fb(q - vec3(0., .55, 0.)) - cl + .05);
     vec3 col = mix(uHorizon, uTop, smoothstep(0., .5, y)); vec3 sd = normalize(uDisc.xyz); float a = acos(clamp(dot(d, sd), -1., 1.)); 
     float T = mix(1.0, uSkyT, smoothstep(.02, .75, y)); T += .5 * exp(-a * 3.2); T = mix(T, mix(1.25, .62, under), c1); col = mix(col, mix(uPaper, vec3(1., .98, .9), .4), c1 * .7);
     float w = clamp(.86 - T * .82, 0., .8); float i = cut(y * 9. + (n3(d * 3.) - .5) * .25 + d.x * .3, w) ;
     vec3 up = abs(sd.y) > .9 ? vec3(1., 0., 0.) : vec3(0., 1., 0.); vec3 u = normalize(cross(sd, up)), v = cross(sd, u); float an = atan(dot(d, v), dot(d, u)); float R = uDisc.w; if (a < R) { vec2 cp = vec2(dot(d, u), dot(d, v)) / R; float cr = n3(vec3(cp * 2.3, 5.)) * .6 + n3(vec3(cp * 5.1, 2.)) * .4; col = uDiscC * mix(.86, 1.04, step(.47, cr)); i = max(smoothstep(.006, .003, abs(a - R + .004)), cut(cp.y * 9. + cp.x, .34 * smoothstep(.52, .4, cr) + .5 * smoothstep(.35, 1., dot(cp, vec2(.6, -.5)))) * .8); c1 *= .0; } else { float ray = smoothstep(.62, .75, abs(fract(an * 28. / 6.28318) - .5) * 2.) * step(R + .022, a) * smoothstep(R + .15 + .08 * h1(floor(an * 28. / 6.28318 + .5)), R + .1, a); i = max(i * (1. - .6 * exp(-a * 5.)), ray * (1. - c1)); col = mix(col, uDiscC, exp(-a * 4.5) * .7 * (1. - c1)); }
     float ce = abs(cl - .545); i = max(i, smoothstep(1.8, .6, ce / max(fwidth(cl), 1e-4)) * smoothstep(0., .08, y) * step(R, a) * .9);
     vec3 g = floor(d * 46.); float hs = h3(g + 7.); vec3 fr = fract(d * 46.) - .5; if (uStars > .01 && hs > .988 && y > .02 && c1 < .3) { float r = length(fr); float st = step(r, .16 + .1 * sin(uTime * 2. + hs * 900.)); col = mix(col, vec3(1., .95, .7), st * uStars); i *= 1. - st * uStars; }
     oC = vec4(col, i); oN = vec4(.5, .5, 0., 1.); }`}));i.frustumCulled=!1,i.renderOrder=-10,mt.add(i),rt.sky=i;let e=s0(new va(1,3).deleteAttribute("uv").deleteAttribute("normal"));{let a=e.attributes.position;for(let c=0;c<a.count;c++){let h=q().fromBufferAttribute(a,c);h.multiplyScalar(1+.14*Math.sin(h.x*5)*Math.sin(h.y*6+h.z*4)),a.setXYZ(c,h.x,h.y,h.z)}e.computeVertexNormals(),e.setAttribute("uv",new kt(new Float32Array(a.count*2),2))}let t=GS(),n=2.5;for(let a=0;a<4;a++){let h=44+a*9,u=new Lt,d=[],f=[],p=[],_=M=>-.6+a*2+Math.sin(M*5+a*2.1)*(1.1+a*.5)+Math.sin(M*13+a*5)*.6+Math.sin(M*3+a)*.9;for(let M=0;M<=200;M++){let S=M/200*Math.PI*2,b=Math.cos(S),x=Math.sin(S),w=_(S),L=1;for(let[C,U]of[[h-9,-6],[h-2.4,w-.7],[h,w],[h+3,w-2]])d.push(n+b*C*L,U,x*C),p.push(0,0)}for(let M=0;M<200;M++)for(let S=0;S<3;S++){let b=M*4+S;f.push(b,b+1,b+4,b+1,b+5,b+4)}u.setAttribute("position",new Ze(d,3)),u.setAttribute("uv",new Ze(p,2)),u.setIndex(f),u.computeVertexNormals();let m=new tt(u,_i({color:["#c9c2a8","#d2cbb2","#dcd6c2","#e6e0d0"][a],double:!0,bri:1.05+a*.12}));m.frustumCulled=!1,mt.add(m),f0.push(m);let g=60-a*8,y=new Li(t,_i({color:["#4a463e","#5f5a50","#7a7466","#96907f"][a]}),g),T=new Ge;y.frustumCulled=!1;for(let M=0;M<g;M++){let S=Math.random()*6.283,b=Se(.8,1.5)*(1+a*.2);T.compose(q(n+Math.cos(S)*(h-.6),_(S)-.2,Math.sin(S)*(h-.6)),new tn().setFromAxisAngle(q(0,1,0),Se(6)),q(b,b*Se(.9,1.4),b)),y.setMatrixAt(M,T)}mt.add(y),f0.push(y)}let s=new tt(new Ni(46,48).rotateX(-Math.PI/2),_i({color:"#d8d0b4",bri:1.05}));s.position.set(n,-.13,0),mt.add(s);let r=[];for(let a=0;a<200&&r.length<46;a++){let c=Math.random()*6.283,h=Se(17,40),u=n+Math.cos(c)*h*1.35,d=Math.sin(c)*h;Math.abs(d)<13&&u>-34&&u<38||r.push([u,d])}let o=new Li(t,_i({color:"#3f3b34"}),r.length),l=new Ge;r.forEach(([a,c],h)=>{let u=Se(1.2,2.3);l.compose(q(a,-.2,c),new tn().setFromAxisAngle(q(0,1,0),Se(6)),q(u,u*Se(.95,1.3),u)),o.setMatrixAt(h,l)}),o.frustumCulled=!1,mt.add(o)}var Tf={dawn:{w:[.62,.6,.22],paper:Ke("#c6c2ae"),lamp:Ke("#e7b45c"),sky:.5,star:0,top:Ke("#8f9a98"),hor:Ke("#dcc79a"),disc:[.85,.16,-.3,.05],dc:Ke("#e9d8a6"),amb:.46,key:.5,live:.98,ink:Ke("#171417"),fog:.75},day:{w:[.9,.34,.04],paper:Ke("#ddd2b4"),lamp:Ke("#eebd62"),sky:.3,star:0,top:Ke("#a3aaa2"),hor:Ke("#d8cba6"),disc:[-.62,.42,.55,.05],dc:Ke("#f1e7c8"),amb:.5,key:.85,live:1,ink:Ke("#131013"),fog:.42},noon:{w:[.96,.3,.04],paper:Ke("#e0d6ba"),lamp:Ke("#eebd62"),sky:.32,star:0,top:Ke("#a9b0a6"),hor:Ke("#dfd3b0"),disc:[-.35,.62,.6,.05],dc:Ke("#f1e7c8"),amb:.52,key:.88,live:1,ink:Ke("#131013"),fog:.36},dusk:{w:[.3,.95,.42],paper:Ke("#a08d86"),lamp:Ke("#e9a440"),sky:.16,star:.3,top:Ke("#4a3a56"),hor:Ke("#c23f27"),disc:[-.86,.17,.42,.12],dc:Ke("#a81f1c"),amb:.32,key:.45,live:1.04,ink:Ke("#170f18"),fog:.5},night:{w:[0,1.1,.8],paper:Ke("#4d6168"),lamp:Ke("#eba53c"),sky:.06,star:.9,top:Ke("#1d2b38"),hor:Ke("#587079"),disc:[.5,.44,-.75,.15],dc:Ke("#e6e9cf"),amb:.2,key:.34,live:1.16,ink:Ke("#090d14"),fog:.7}},v0=i=>Object.fromEntries(Object.entries(i).map(([e,t])=>[e,t.isColor?t.clone():Array.isArray(t)?[...t]:t])),Ht=v0(Tf.day),Ef="day",Ja=()=>Ef;function cs(i,e){Ef=i,e&&(Ht=v0(Tf[i]))}var Tn={a:q(),b:q()},p0={garden:[1,0],lane:[1,.8],glasshouse:[.95,.5],workshop:[.7,1.5],shop:[.72,1.2]},ur=[1,1];function Af(i,e){let t=Tf[Ef],n=1-Math.exp(-1.2*i);for(let l in t)t[l].isColor?Ht[l].lerp(t[l],n):Array.isArray(t[l])?t[l].forEach((a,c)=>Ht[l][c]=zn(Ht[l][c],a,n)):Ht[l]=zn(Ht[l],t[l],n);let s=p0[e]||p0.workshop;ur[0]=We(ur[0],s[0],3,i),ur[1]=We(ur[1],s[1],3,i);let r=1+.06*Math.sin(rt.time*11)*Math.sin(rt.time*7.3)+.03*Math.sin(rt.time*23.7);pt.uTime.value=rt.time,pt.uFlick.value=r,pt.uW.value.set(Ht.w[0],Ht.w[1]*rt.lampsOff,Ht.w[2]),pt.uPaper.value.copy(Ht.paper),pt.uLampC.value.copy(Ht.lamp),pt.uLiveK.value=Ht.live,pt.uAmb.value=Ht.amb*ur[0],pt.uKey.value=Ht.key*ur[0];let o=Ht.w[1]*rt.lampsOff*ur[1];pt.uL1.value.set(Tn.a.x,Tn.a.y,Tn.a.z,o*1.5),pt.uL2.value.set(Tn.b.x,Tn.b.y,Tn.b.z,o*1.3),Rs.uSkyT.value=Ht.sky,Rs.uStars.value=Ht.star,Rs.uDisc.value.set(...Ht.disc),Rs.uDiscC.value.copy(Ht.dc),Rs.uTop.value.copy(Ht.top),Rs.uHorizon.value.copy(Ht.hor),yi.uniforms.inkC.value.copy(Ht.ink),yi.uniforms.fogC.value.copy(Ht.paper).lerp(Ht.hor,.35),yi.uniforms.fog.value=Ht.fog}var VS="out vec2 v0; void main(){ v0 = uv; gl_Position = vec4(position.xy, 0., 1.); }",yi=new Yn({glslVersion:fo,depthTest:!1,depthWrite:!1,vertexShader:VS,fragmentShader:`precision highp float; in vec2 v0; out vec4 o; uniform sampler2D tC, tN, tD; uniform vec2 res; uniform vec3 inkC, fadeCol; uniform float time, fade, thumb, near, far, lw, vig, fog, woozy, bleed; uniform vec3 fogC, bleedC;
float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); } float n2(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
float iz(vec2 u){ float d = texture(tD, u).r; return (far - d * (far - near)) / (near * far); }      // 1/depth is flat on flat things
vec3 dec(vec2 e){ e = e * 2. - 1.; vec3 n = vec3(e, 1. - abs(e.x) - abs(e.y)); if (n.z < 0.) n.xy = (1. - abs(n.yx)) * vec2(n.x >= 0. ? 1. : -1., n.y >= 0. ? 1. : -1.); return normalize(n); }
void main(){ float S = res.y / 1080.; vec2 px = 1. / res; vec2 v = v0 + woozy * vec2(sin(v0.y * 9. + time * 1.7) * .012, sin(v0.x * 7. - time * 1.3) * .014) * (1. - thumb); vec2 wob = (vec2(n2(v * res / (9. * S)), n2(v * res / (9. * S) + 40.)) - .5) * 1.7 * S * px * (1. - thumb * .6); vec2 u = v + wob;
 float z0 = iz(u), z = 1. / z0; vec4 N0 = texture(tN, u); vec3 n0 = dec(N0.xy); float r = lw * S * clamp(3.2 / (z + .9), .55, 1.7) * (.85 + .5 * n2(v * res / (60. * S)));
 float s = 0., e = 0.; for (int i = 0; i < 4; i++) { vec2 d = (i == 0 ? vec2(1., 0.) : i == 1 ? vec2(0., 1.) : i == 2 ? vec2(.7, .7) : vec2(.7, -.7)) * r * px; float a = iz(u + d), b = iz(u - d); s = max(s, smoothstep(.05, .13, abs(a + b - 2. * z0) / min(z0, min(a, b))));
  vec4 A = texture(tN, u + d * .62), B = texture(tN, u - d * .62); e = max(e, smoothstep(.3, .62, 1. - dot(dec(A.xy), dec(B.xy)))); e = max(e, smoothstep(.004, .012, abs(A.z - B.z)) * .85); }
 float line = max(s, e * .92); float far_ = smoothstep(9., 60., z); line *= 1. - .5 * far_;
 vec4 c0 = texture(tC, v + wob * .5); float hi = c0.a * (1. - .45 * far_); 
 // the colour block, a hair out of register
 vec3 col = texture(tC, v - vec2(1.6, -1.3) * S * px * (1. - thumb)).rgb; float mx = max(col.r, max(col.g, col.b)); if (mx > 1.) col = mix(col / mx, vec3(1.), min(.35, (mx - 1.) * .5));
 float fg = fog * smoothstep(5., 46., z) * step(texture(tD, v).r, .9999); col = mix(col, fogC, fg * .8); hi *= 1. - fg * .85; line *= 1. - fg * .7; float ink_ = max(clamp(hi, 0., 1.), line); float grit = n2(v * res / (2.1 * S)) * .5 + n2(v * res / (5. * S)) * .5; ink_ *= mix(1., smoothstep(.02, .42, grit + ink_ * .3), .55);
 float fib = n2(v * res / vec2(2.4, 1.8) / S) - .5, blot = n2(v * vec2(5.5, 3.5)) - .5; vec3 p = col * (1. + fib * .055 + blot * .07 * (1. - thumb)); vec2 q = (v - .5) * vec2(1.12, 1.); p *= 1. - vig * smoothstep(.32, .86, length(q)) * .55;
 vec3 c = mix(p, inkC, ink_ * .955); 
 if (thumb > .5) { float a = step(texture(tD, v).r, .99999); float al = max(a, line); o = vec4(mix(texture(tC, v).rgb, inkC, max(line, c0.a * a)), al); return; }
 float vg = smoothstep(.3, .95, length(q)); c = mix(c, bleedC, bleed * vg * (.6 + .4 * sin(time * 5.2))); o = vec4(mix(c, fadeCol, fade), 1.); }`,uniforms:{tC:{value:null},tN:{value:null},tD:{value:null},res:{value:new ne(1,1)},time:{value:0},fade:{value:0},fadeCol:{value:Ke("#17120f")},inkC:{value:Ke("#1c1719")},thumb:{value:0},near:{value:.06},far:{value:160},lw:{value:1.95},vig:{value:1},fog:{value:.4},fogC:{value:Ke("#ddd2b4")},woozy:{value:0},bleed:{value:0},bleedC:{value:Ke("#a3142a")}}}),yo=yi.uniforms,_0=(i,e,t)=>{let n=new bn(i,e,{count:2,type:Kn,samples:t,minFilter:Yt,magFilter:Yt,depthTexture:new mi(i,e,mn)});return n.textures[1].minFilter=n.textures[1].magFilter=Pt,n};function Rf(i){return Kt=new vh({canvas:i,antialias:!1,powerPreference:"high-performance",preserveDrawingBuffer:!!window.__TEST}),Kt.outputColorSpace=fn,Kt.info.autoReset=!1,rt.renderer=Kt,wh=new Ys,yf=new rs(-1,1,1,-1,0,1),xf=new tt(new On(2,2),yi),xf.frustumCulled=!1,wh.add(xf),vo(),addEventListener("resize",vo),Kt}function vo(){let i=innerWidth,e=innerHeight,t={low:.8,medium:1.1,high:1.6}[rt.quality],n=window.__TEST?1:Math.min(devicePixelRatio||1,t);!window.__TEST&&rt.quality==="high"&&e*n<1e3&&(n=Math.min(1.5,1e3/e*n)),Kt.setPixelRatio(n),Kt.setSize(i,e,!1);let s=Math.max(2,Math.floor(i*n)),r=Math.max(2,Math.floor(e*n));dr?.dispose(),dr=_0(s,r,rt.quality==="low"?0:4),Rt.aspect=i/e,Rt.updateProjectionMatrix(),yi.uniforms.res.value.set(s,r),pt.uPx.value=6.6*r/1080+1.1}function Cf(){Kt.info.reset(),Kt.setRenderTarget(dr),Kt.clear(),Kt.render(mt,Rt);let i=yi.uniforms;i.tC.value=dr.textures[0],i.tN.value=dr.textures[1],i.tD.value=dr.depthTexture,i.near.value=Rt.near,i.far.value=Rt.far,i.thumb.value=0,i.time.value=rt.time,Kt.setRenderTarget(null),Kt.render(wh,yf)}var Eh=600,vi,m0=0,If=[];function Pf(){vi=new Lt;let i=n=>new kt(new Float32Array(Eh*n),n).setUsage(_d);vi.setAttribute("position",i(3)),vi.setAttribute("acol",i(4)),vi.setAttribute("size",i(1)),vi.setAttribute("kind",i(1));let e=gn({v:"in vec4 acol; in float size, kind; out vec4 vC; flat out float vK; uniform float hh; void main(){ vC = acol; vK = kind; vec4 p = modelViewMatrix * vec4(position, 1.); gl_PointSize = size * hh * projectionMatrix[1][1] / -p.z * .5; gl_Position = projectionMatrix * p; if (acol.a <= .001) gl_Position = vec4(2., 2., 2., 1.); }",f:"in vec4 vC; flat in float vK; void main(){ vec2 q = gl_PointCoord * 2. - 1.; float r = length(q); if (vK > 1.5) { float s = pow(abs(q.x), .55) + pow(abs(q.y), .55); if (s > 1.) discard; lay(vC.rgb, 0., vec3(0., 0., 1.), .5); } else if (vK < -.5) { if (r > 1. || r < .93) discard; lay(uPaper, .8, vec3(0., 0., 1.), .5); } else { if (r > .92) discard; lay(vC.rgb, 0., vec3(0., 0., 1.), fract(vC.a * 7.)); } }",u:{hh:{value:800}}}),t=new Js(vi,e);t.frustumCulled=!1,mt.add(t),rt.pts=t;for(let n=0;n<Eh;n++)If.push({life:0})}function Tt(i,e={}){let t=e.n??12;for(let n=0;n<t;n++){let s=If[m0=(m0+1)%Eh],r=Ke(Array.isArray(e.color)?Ah(e.color):e.color??"#ffffff"),o=Se(Math.PI*2),l=Se(-1,1),a=(e.speed??1)*Se(.4,1.2),c=e.spread??.1;s.x=i.x+Se(-c,c),s.y=i.y+Se(-c,c),s.z=i.z+Se(-c,c),s.vx=Math.cos(o)*a*Math.sqrt(1-l*l),s.vy=l*a+(e.up??0),s.vz=Math.sin(o)*a*Math.sqrt(1-l*l),s.g=e.grav??0,s.drag=e.drag??2.5,s.life=s.max=(e.life??1)*Se(.6,1.2),s.size=(e.size??.2)*Se(.6,1.3)*.62,s.grow=e.grow??0,s.r=r.r,s.gg=r.g,s.b=r.b,s.soft=(e.alpha??1)<.25?-1:e.soft??1,s.wob=e.wob??0,s.ph=Se(9),s.soft>1.5&&(s.size*=2)}}function Lf(i){let e=vi.attributes.position.array,t=vi.attributes.acol.array,n=vi.attributes.size.array,s=vi.attributes.kind.array;for(let r=0;r<Eh;r++){let o=If[r];if(o.life<=0){n[r]=0,t[r*4+3]=0;continue}o.life-=i;let l=Math.exp(-o.drag*i);o.vx*=l,o.vy=o.vy*l-o.g*i,o.vz*=l,o.x+=(o.vx+Math.sin(rt.time*2+o.ph)*o.wob)*i,o.y+=o.vy*i,o.z+=o.vz*i;let a=o.life/o.max;e[r*3]=o.x,e[r*3+1]=o.y,e[r*3+2]=o.z,t[r*4]=o.r,t[r*4+1]=o.gg,t[r*4+2]=o.b,t[r*4+3]=.3+o.ph*.07,n[r]=o.size*(1+o.grow*(1-a))*un(a*2.4)*un((1-a)*9+.3),s[r]=o.soft}for(let r of["position","acol","size","kind"])vi.attributes[r].needsUpdate=!0;rt.pts.material.uniforms.hh.value=dr.height}var fr={flask:[[0,0],[.2,0],[.33,.06],[.4,.2],[.4,.36],[.3,.52],[.15,.62],[.1,.72],[.1,.98],[.15,1.02],[.15,1.06]],vial:[[0,0],[.16,0],[.2,.04],[.2,.74],[.17,.84],[.09,.91],[.09,1.04],[.13,1.07],[.13,1.1]],jar:[[0,0],[.26,0],[.31,.05],[.31,.55],[.27,.65],[.22,.69],[.22,.75],[.26,.78],[.26,.82]],big:[[0,0],[.4,0],[.47,.06],[.47,.82],[.42,.98],[.3,1.06],[.3,1.15],[.36,1.19],[.36,1.25]],onion:[[0,0],[.24,0],[.44,.1],[.5,.28],[.42,.46],[.2,.62],[.09,.8],[.085,1.2],[.13,1.24],[.13,1.28]],square:[[0,0],[.24,0],[.28,.04],[.28,.5],[.22,.62],[.1,.68],[.1,.86],[.14,.88],[.14,.92]]},WS=(i,e)=>new tr(i.map(t=>new ne(...t))).getPoints(e);function Ch(i){return gn({side:an,v:Cs,f:"in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform vec3 c; uniform float h, top; void main(){ vec3 n = normalize(vN); float sc = top, y = vU.y; float s = smoothstep(.02, .0, abs(vU.x - .5)); if (y < h) { vec3 k = c * (.86 + .24 * y / max(h, .01)); k = mix(vec3(dot(k, vec3(.33))), k, 1.25) * uLiveK; float hl = step(abs(n.x + .52), .1) * step(.1, n.z); float bub = 0.; vec3 g = floor(vP * 26. + vec3(0., -uTime * 2.4, 0.)); vec3 f = fract(vP * 26. + vec3(0., -uTime * 2.4, 0.)) - .5; if (h3(g) > .972 && length(f) < .3) k = mix(k, vec3(1.), .5); k = mix(k, vec3(1.), hl * .5); float meni = smoothstep(.022, .006, h - y); lay(k, meni * .0, n, vI); } else { float hl = step(abs(n.x + .5), .09); lay(mix(uPaper, vec3(1.), .35 + .4 * hl), hatch(vP, n, .74 + .3 * n.x + .2, vI) * .7, n, fract(vI + .31)); } }",u:{c:{value:Ke(i)},h:{value:.6},top:{value:1},uId:{value:($a+=.618)%1}}})}function y0(i,e={}){return gn({v:Cs,side:e.double?an:kn,f:"in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform sampler2D map; void main(){ lay(mix(uPaper, vec3(1.), .25), texture(map, vU).a * .92, normalize(vN), vI); }",u:{map:{value:i},uId:{value:($a+=.618)%1}}})}function pr(i="flask",e="#2fd0a6",t=.7,n={}){let s=new Ft,r=fr[i],o=Math.max(...r.map(u=>u[1])),l=i==="square"?r.map(u=>new ne(...u)):WS(r.slice(1),36);i!=="square"&&l.unshift(new ne(0,0));let a=new _a(l,30);{let u=a.attributes.position,d=a.attributes.uv;for(let f=0;f<u.count;f++)d.setY(f,u.getY(f)/o)}let c=Ch(e);c.uniforms.h.value=t*.82;let h=new tt(a,c);if(s.add(h),n.stopper!==!1){let u=It("stopper_"+i);s.add(u),s.userData.stopper=u}if(n.label){let u=o*(["flask","onion"].includes(i)?.28:.33),d=Math.max(...r.filter(S=>Math.abs(S[1]-u)<.1).map(S=>S[0]),0);for(let S=1;S<r.length;S++)if(r[S][1]>=u){let b=r[S-1],x=r[S];d=Math.max(d*0,zn(b[0],x[0],(u-b[1])/Math.max(1e-4,x[1]-b[1])));break}let f=Math.PI*.46,p=document.createElement("canvas");p.width=256,p.height=Math.round(256*.19/(d*f));let _=p.getContext("2d");_.fillStyle="#000",_.textAlign="center",_.textBaseline="middle";let m=[""];for(let S of n.label.split(" "))(m.at(-1)+" "+S).length>14&&m.at(-1)?m.push(S):m[m.length-1]=(m.at(-1)+" "+S).trim();let g=Math.min(3,m.length),y=Math.min(p.height/g*.92,54);m.slice(0,g).forEach((S,b)=>{_.font=`700 ${y}px Caveat`;let x=_.measureText(S).width;x>240&&(_.font=`700 ${y*240/x}px Caveat`),_.fillText(S,128,p.height*(b+.5)/g)});let T=new js(p);T.anisotropy=4;let M=new tt(new Qs(d+.035,d+.035,.2,24,1,!0,-f/2,f),y0(T));M.position.y=u,s.add(M)}return s.userData.liquid=c,s.userData.top=o,s.userData.kind=i,s.userData.fill=u=>c.uniforms.h.value=u*.82,s}function M0(){}var _f={};function Mo(i,e,t={}){if(_f[i])return _f[i];let n=192,s=_0(n,n,4),r=new bn(n,n),o=new Ys;o.add(e),e.updateMatrixWorld(!0);let l=new Cn().setFromObject(e),a=l.getCenter(q()),c=l.getSize(q()),h=Math.max(c.x,c.y,c.z*.7)*.56,u=new en(14,1,.5,60),d=h/Math.tan(7*Math.PI/180);u.position.copy(a).add(q(0,(t.up??1.1)*d*.2,d)),u.near=Math.max(.05,d-4),u.far=d+6,u.updateProjectionMatrix(),u.lookAt(a);let f={a:pt.uAmb.value,k:pt.uKey.value,p:pt.uPaper.value.clone(),x:pt.uPx.value,l1:pt.uL1.value.w,l2:pt.uL2.value.w,lv:pt.uLiveK.value,ik:yi.uniforms.inkC.value.clone()};pt.uAmb.value=.8,pt.uKey.value=.7,pt.uPaper.value.copy(Ke("#fbf3dd")),pt.uPx.value=4.6,pt.uL1.value.w=pt.uL2.value.w=0,pt.uLiveK.value=1,yi.uniforms.inkC.value.copy(Ke("#1c1719"));let p=yi.uniforms,_=p.res.value.clone(),m=p.lw.value;Kt.setRenderTarget(s),Kt.setClearColor(0,0),Kt.clear(),Kt.render(o,u),p.tC.value=s.textures[0],p.tN.value=s.textures[1],p.tD.value=s.depthTexture,p.near.value=u.near,p.far.value=u.far,p.res.value.set(n,n),p.thumb.value=1,p.lw.value=t.lw??7,Kt.setRenderTarget(r),Kt.clear(),Kt.render(wh,yf),p.thumb.value=0,p.res.value.copy(_),p.lw.value=m;let g=new Uint8Array(n*n*4);Kt.readRenderTargetPixels(r,0,0,n,n,g),Kt.setRenderTarget(null),pt.uAmb.value=f.a,pt.uKey.value=f.k,pt.uPaper.value.copy(f.p),pt.uPx.value=f.x,pt.uL1.value.w=f.l1,pt.uL2.value.w=f.l2,pt.uLiveK.value=f.lv,yi.uniforms.inkC.value.copy(f.ik);let y=document.createElement("canvas");y.width=y.height=n;let T=y.getContext("2d"),M=T.createImageData(n,n);for(let S=0;S<n;S++)M.data.set(g.subarray((n-1-S)*n*4,(n-S)*n*4),S*n*4);return T.putImageData(M,0,0),s.dispose(),r.dispose(),_f[i]=y.toDataURL()}function Nf(i){let e=x0.load(i);return e.colorSpace=$n,gn({v:Cs,f:"in vec2 vU; in vec3 vP, vN, vW; flat in float vI; uniform sampler2D map; void main(){ vec4 c = texture(map, vU); float d = min(c.r, min(c.g, c.b)); float k = max(c.r, max(c.g, c.b)); float ik = c.a * smoothstep(.34, .16, k); lay(mix(mix(uPaper, vec3(1.), .3), c.rgb, c.a * (1. - ik)), ik, normalize(vN), vI); }",u:{map:{value:e},uId:{value:($a+=.618)%1}}})}var Sp={};Fo(Sp,{G:()=>v,REACH:()=>Mp,allowed:()=>G0,ambience:()=>Ns,blocked:()=>No,buildNav:()=>pp,fade:()=>_r,frame:()=>_p,furnish:()=>mp,hourName:()=>vr,nearStation:()=>R1,refresh:()=>Dn,roomAt:()=>Kh,route:()=>Yh,showForage:()=>gp,showShelf:()=>dl,stations:()=>Ps,update:()=>bp});var Xe,ii,ja,Qa,Uf={},b0={},hs={on:!0,sfx:.9,music:.5},XS=()=>window.__BASE||"./";async function Of(i){return Uf[i]?Uf[i]:Uf[i]=fetch(XS()+`snd/${i}.mp3`).then(e=>e.arrayBuffer()).then(e=>Xe.decodeAudioData(e)).catch(()=>null)}function Lh(){if(window.__TEST)return;if(Xe){Xe.resume();return}try{Xe=new AudioContext}catch{return}ii=Xe.createGain(),ii.gain.value=hs.on?1:0;let i=Xe.createDynamicsCompressor();ii.connect(i),i.connect(Xe.destination),ja=Xe.createGain(),ja.gain.value=hs.music,ja.connect(ii),Qa=Xe.createGain(),Qa.gain.value=.5,Qa.connect(ii);for(let e of["pop","snip","page","thunk","whoosh","plop","chime","clink","rustle1","rustle2","rustle3","crunch","cork","clunk","uncork","splash","creak","fizz","hiss"])Of(e);for(let e in Ph)Wt(e,Ph[e]);qS()}function w0(i){hs.on=i,ii&&ii.gain.linearRampToValueAtTime(i?1:0,Xe.currentTime+.2)}async function qe(i,e=.6,t=1){if(!Xe)return;let n=await Of(i);if(!n)return;let s=Xe.createBufferSource(),r=Xe.createGain();s.buffer=n,s.playbackRate.value=t*(.96+Math.random()*.08),r.gain.value=e*hs.sfx,s.connect(r),r.connect(ii),s.start()}var Ph={};async function Wt(i,e=.4,t="amb"){if(Ph[i]=e,!Xe)return;let n=b0[i];if(!n){if(e<=0)return;n=b0[i]={g:Xe.createGain()},n.g.gain.value=0,n.g.connect(t==="music"?ja:t==="sfx"?ii:Qa);let s=await Of(i);if(!s)return;let r=n.s=Xe.createBufferSource();r.buffer=s,r.loop=!0,r.connect(n.g),r.start()}n.g.gain.cancelScheduledValues(Xe.currentTime),n.g.gain.setTargetAtTime(Ph[i],Xe.currentTime,.35)}var S0=[0,2,3,7,8,12,14,15,19,20,24,26,27,31];function Wi(i,e=.22,t="marimba"){if(!Xe)return;let n=330*Math.pow(2,S0[Math.min(i,S0.length-1)]/12),s=Xe.currentTime;for(let[r,o,l]of t==="glass"?[[1,1,1.4],[2.76,.35,.7],[5.4,.12,.35]]:[[1,1,.45],[3.9,.3,.14],[9.2,.08,.06]]){let a=Xe.createOscillator(),c=Xe.createGain();a.frequency.value=n*r,c.gain.setValueAtTime(0,s),c.gain.linearRampToValueAtTime(e*o*hs.sfx,s+.005),c.gain.exponentialRampToValueAtTime(1e-4,s+l),a.connect(c),c.connect(ii),a.start(s),a.stop(s+l+.05)}}function bi(i,e=.16){i.forEach((t,n)=>setTimeout(()=>Wi(t,e,"glass"),n*95))}var Ih=null;function qS(){let i=Xe.createGain();i.gain.value=0,i.connect(ja);let e=Xe.createBiquadFilter();e.type="lowpass",e.frequency.value=210,e.connect(i);for(let[h,u]of[[55,.5],[55.6,.5],[82.1,.22],[110.7,.12]]){let d=Xe.createOscillator(),f=Xe.createGain();d.type="sawtooth",d.frequency.value=h,f.gain.value=u*.16;let p=Xe.createOscillator(),_=Xe.createGain();p.frequency.value=.05+Math.random()*.08,_.gain.value=u*.1,p.connect(_),_.connect(f.gain),d.connect(f),f.connect(e),d.start(),p.start()}let t=Xe.createBuffer(1,Xe.sampleRate*4,Xe.sampleRate),n=t.getChannelData(0),s=0;for(let h=0;h<n.length;h++)s=s*.985+(Math.random()*2-1)*.015,n[h]=s*9;let r=Xe.createBufferSource(),o=Xe.createBiquadFilter(),l=Xe.createGain();r.buffer=t,r.loop=!0,o.type="bandpass",o.Q.value=3,o.frequency.value=420,l.gain.value=.1;let a=Xe.createOscillator(),c=Xe.createGain();a.frequency.value=.09,c.gain.value=190,a.connect(c),c.connect(o.frequency),a.start(),r.connect(o),o.connect(l),l.connect(Qa),r.start(),Ih={out:i,wg:l},Ff(.5,.12)}function Ff(i,e){Ih&&(Ih.out.gain.setTargetAtTime(i,Xe.currentTime,2),Ih.wg.gain.setTargetAtTime(e,Xe.currentTime,2))}function T0(i=.12){if(Xe)for(let e=0;e<3;e++){let t=Xe.currentTime+e*.34,n=Xe.createOscillator(),s=Xe.createOscillator(),r=Xe.createGain(),o=Xe.createBiquadFilter(),l=Xe.createGain();n.type="sawtooth",n.frequency.setValueAtTime(640,t),n.frequency.exponentialRampToValueAtTime(410,t+.24),s.frequency.value=62,r.gain.value=170,s.connect(r),r.connect(n.frequency),o.type="bandpass",o.frequency.value=1350,o.Q.value=1.6,l.gain.setValueAtTime(0,t),l.gain.linearRampToValueAtTime(i,t+.03),l.gain.exponentialRampToValueAtTime(.001,t+.26),n.connect(o),o.connect(l),l.connect(ii),n.start(t),s.start(t),n.stop(t+.3),s.stop(t+.3)}}function bo(i=.1){if(!Xe)return;let e=Xe.currentTime;for(let t of[1,1.06,1.51]){let n=Xe.createOscillator(),s=Xe.createGain();n.type="triangle",n.frequency.setValueAtTime(900*t,e),n.frequency.exponentialRampToValueAtTime(1900*t,e+.09),n.frequency.exponentialRampToValueAtTime(700*t,e+.5),s.gain.setValueAtTime(0,e),s.gain.linearRampToValueAtTime(i,e+.03),s.gain.exponentialRampToValueAtTime(.001,e+.55),n.connect(s),s.connect(ii),n.start(e),n.stop(e+.6)}}var Ao={};Fo(Ao,{ICON:()=>mr,advance:()=>JS,bars:()=>$S,big:()=>ds,caption:()=>To,catFace:()=>Wf,closeSheet:()=>ri,corner:()=>wo,cross:()=>Kf,el:()=>bt,esc:()=>Et,float:()=>gr,grabEl:()=>sl,hint:()=>nn,hintNow:()=>KS,hud:()=>Oh,hudSet:()=>Vf,hudShow:()=>wi,hush:()=>qf,letter:()=>jS,pin:()=>Uh,puffCut:()=>Yf,roomsEl:()=>Xi,say:()=>ZS,setActs:()=>Eo,setCatFace:()=>Xf,setMeter:()=>En,setTray:()=>nl,sheet:()=>oi,sheetOpen:()=>Nn,stickEl:()=>il,toScreen:()=>Si,toast:()=>Ln,tr:()=>Fh,updatePins:()=>Gf});var E0=document.getElementById("ui"),bt=(i,e="",t="div",n=E0)=>{let s=document.createElement(t);return i&&(s.className=i),s.innerHTML=e,n?.appendChild(s),s},Et=i=>String(i??"").replace(/[&<>"]/g,e=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[e]),si=(i,e="")=>`<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${e}>${i}</svg>`,mr={garden:si('<path d="M16 28V14M16 18c-6 0-9-3-9-9 6 0 9 3 9 9zM16 15c0-5 3-8 8-8 0 6-3 8-8 8z"/><path d="M6 28h20"/>'),glasshouse:si('<path d="M5 28V13L16 4l11 9v15zM16 4v24M5 17h22"/>'),workshop:si('<path d="M6 14h20c1 9-3 14-10 14S5 23 6 14zM4 14h24M9 28l-2 2M23 28l2 2"/><path d="M12 9c0-2 2-2 2-4M18 9c0-2 2-2 2-4"/>'),shop:si('<path d="M12 4h8M14 4v7l-6 11c-2 4 0 6 3 6h10c3 0 5-2 3-6l-6-11V4M10 20h12"/>'),lane:si('<path d="M13 29 15 4M19 29 17 4M7 9h8l3 3-3 3H7z"/>'),bag:si('<path d="M6 12h20l-2 16H8zM11 12c0-9 10-9 10 0"/>'),book:si('<path d="M16 8c-3-3-7-3-11-3v20c4 0 8 0 11 3 3-3 7-3 11-3V5c-4 0-8 0-11 3zM16 8v20"/>'),cog:si('<circle cx="16" cy="16" r="4.4"/><path d="M16 4v4M16 24v4M4 16h4M24 16h4M7.5 7.5l3 3M21.500 21.500l3 3M24.500 7.500l-3 3M10.500 21.500l-3 3"/>'),coin:si('<circle cx="16" cy="16" r="11" fill="#e0a93f" stroke="#9a6a1c"/><path d="M12 19c3 3 8 1 8-3s-5-6-8-3" stroke="#9a6a1c"/>'),lamp:si('<path d="M11 12h10l2 13H9zM13 12V8h6v4M16 3v5M8 28h16"/><path d="M16 23c-3-2-1-4 0-6 1 2 3 4 0 6z" fill="#e0a93f"/>'),sun:si('<circle cx="16" cy="16" r="6" fill="#f2b63c" stroke="#c9861e"/><path stroke="#c9861e" d="M16 3v3M16 26v3M3 16h3M26 16h3M7 7l2 2M23 23l2 2M25 7l-2 2M9 23l-2 2"/>'),moon:si('<path d="M21 5a12 12 0 1 0 6 16A10 10 0 0 1 21 5z" fill="#8d95d8" stroke="#5b62a8"/>')},zf=new Set,Nh=q();function Uh(i,e,t=0){let n={node:i,at:e,dy:t};return zf.add(n),A0(n),{remove(){zf.delete(n),i.remove()},node:i,set at(s){n.at=s}}}function Si(i){return Nh.copy(i).project(Rt),{x:(Nh.x*.5+.5)*innerWidth,y:(-Nh.y*.5+.5)*innerHeight,z:Nh.z}}function A0(i){let e=typeof i.at=="function"?i.at():i.at,t=Si(e);t.z>1&&(t.x=innerWidth-t.x,t.y=innerHeight*.7);let n=i.node.firstElementChild?.offsetWidth/2||60,s=i.node.firstElementChild?.offsetHeight||50,r=Ct(t.x,n+10,innerWidth-n-10),o=Ct(t.y+i.dy,s+16,innerHeight-16);i.node.style.transform=`translate(${r.toFixed(1)}px,${o.toFixed(1)}px)`}function Gf(){for(let i of zf)A0(i)}var Oh=bt("hud",`<div class="tag paper day">${mr.sun}<span>Day 1</span></div>`),Fh=bt("tr"),Xi=bt("rooms"),kf=bt("toasts");Oh.classList.add("off");Fh.classList.add("off");Xi.classList.add("off");var YS={dawn:"first light",day:"morning",noon:"afternoon",dusk:"dusk",night:"night"};function Vf(i,e){Oh.querySelector(".day").innerHTML=(e==="night"||e==="dusk"?mr.moon:mr.sun)+`<span>Day ${i}, ${YS[e]}</span>`}var wi=i=>{for(let e of[Oh,Fh,Xi])e.classList.toggle("off",!i)};function wo(i,e,t){let n=bt("ib",mr[i],"button",Fh);return n.title=e,n.setAttribute("aria-label",e),n.onclick=()=>{qe("page",.3),t()},n}function Ln(i,e){let t=bt("toast paper",(e?`<img src="${e}" alt="">`:"")+`<span>${Et(i)}</span>`,"div",kf);for(setTimeout(()=>t.remove(),3500);kf.children.length>4;)kf.firstChild.remove()}var Bf=null,Hf="",Wf="",Xf=i=>Wf=i;function nn(i){i!==Hf&&(Hf=i,Bf?.remove(),Bf=null,i&&(Bf=bt("hint paper",`<img src="${Wf}" alt=""><span>${Et(i)}</span>`)))}var KS=()=>Hf;function ds(i,e=""){let t=bt("big",Et(i)+(e?`<small>${Et(e)}</small>`:""));setTimeout(()=>t.remove(),2600)}function gr(i,e,t){let n=bt("combo",Et(i));n.style.left=e+"px",n.style.top=t+"px",setTimeout(()=>n.remove(),800)}function To(i){document.querySelector(".cap")?.remove(),i&&bt("cap",Et(i))}var $S=i=>E0.classList.toggle("bars",i),So=null;function ZS(i,e,t,n,s){So?.remove();let r=bt("bub",`<div>${e?`<b>${Et(e)}</b>`:""}<span class="t" aria-hidden="true"></span><div class="ch"></div></div>`);r.firstElementChild.setAttribute("aria-label",t);let o=Uh(r,i,-8);So=o;let l=r.querySelector(".t"),a=r.querySelector(".ch");return l.innerHTML=`<span style="visibility:hidden">${Et(t)}</span>`,r.firstElementChild.style.width=Math.min(Math.max(170,l.firstChild.getBoundingClientRect().width+38),380)+"px",new Promise(c=>{let h=0,u=!1,d=()=>l.innerHTML=Et(t.slice(0,h))+`<span style="visibility:hidden">${Et(t.slice(h))}</span>`,f=()=>{u||(u=!0,clearInterval(p),h=t.length,d(),(n||["Go on"]).forEach((_,m)=>{let g=bt("btn"+(m?" alt":""),Et(_),"button",a);g.onclick=y=>{y.stopPropagation(),qe("pop",.25),o.remove(),So===o&&(So=null),c(m)}}))},p=setInterval(()=>{h+=2,s?.(),h%6<2&&qe("pop",0,1.6+Math.random()*.5),d(),h>=t.length&&f()},window.__TEST?1:32);r.style.pointerEvents="auto",r.onclick=f,o.skip=f})}var qf=()=>{So?.remove(),So=null};function JS(){let i=document.querySelector(".bub");if(!i)return!1;let e=i.querySelector(".ch button");return e?i.querySelectorAll(".ch button").length===1&&e.click():i.click(),!0}var tl=null,Nn=()=>!!tl;function oi(i,{close:e=!0,onclose:t,cls:n=""}={}){ri();let s=bt("veil"),r=bt("sheet paper "+n,(e?'<button class="x" aria-label="Close">\xD7</button>':"")+i,"div",s);tl={vl:s,onclose:t};let o=r.querySelector(".x");return o&&(o.onclick=()=>ri()),e&&(s.onclick=l=>{l.target===s&&ri()}),r.__close=ri,r}function ri(){if(!tl)return;let i=tl;tl=null,i.vl.remove(),i.onclose?.()}function jS(i,e="Fold it away"){return qe("page",.5),new Promise(t=>{let n=oi(`<div class="letter">${Et(i)}</div><div class="row"><button class="btn">${Et(e)}</button></div>`,{close:!1});n.querySelector(".btn").onclick=()=>{qe("page",.4),ri(),t()}})}var el=null,Dh=null,us=null;function nl(i){if(el?.remove(),el=null,!!i){el=bt("tray");for(let e of i){let t=bt("slot"+(e.beck?" beck":""),`<img src="${e.img}" alt=""><span>${Et(e.name)}<small>${Et(e.sub||"")}</small></span>`,"button",el);t.disabled=!!e.off,t.onclick=()=>e.fn(t)}return el}}function Eo(i){if(Dh?.remove(),Dh=null,!!i){Dh=bt("acts");for(let e of i){if(!e)continue;let t=bt("btn "+(e.cls||""),Et(e.name),"button",Dh);t.disabled=!!e.off,e.hold?(t.onpointerdown=n=>{n.preventDefault(),t.setPointerCapture(n.pointerId),e.hold(!0)},t.onpointerup=t.onpointercancel=()=>e.hold(!1)):t.onclick=()=>{qe("pop",.2),e.fn()}}}}function En(i,e,t){if(i==null){us?.remove(),us=null;return}if((!us||us.dataset.l!==i)&&(us?.remove(),us=bt("meter paper",`<span>${Et(i)}</span>${e!==null?'<div class="bar"><i></i></div>':""}<div class="pips"></div>`),us.dataset.l=i),e!==null&&(us.querySelector(".bar i").style.width=Ct(e)*100+"%"),t){let n=Array.from({length:t[1]},(r,o)=>`<i class="${o<t[0]?"on":""}"></i>`).join(""),s=us.querySelector(".pips");s.dataset.h!==n&&(s.dataset.h=n,s.innerHTML=n)}}function Yf(i){qe("whoosh",.55);let e=bt("puffv"),t=innerWidth,n=innerHeight,s=26,r=Math.max(t,n)*.26,o=[];for(let l=0;l<s;l++){let a=l*2.4,c=Math.sqrt(l/s),h=t/2+Math.cos(a)*c*t*.62,u=n/2+Math.sin(a)*c*n*.72,d=bt("","","i",e),f=r*(.75+Math.random()*.6);Object.assign(d.style,{width:f*2+"px",height:f*2+"px",left:h-f+"px",top:u-f+"px",transform:"scale(0)"}),o.push({e:d,d:c,a,s:Math.random()})}return new Promise(l=>{let a=performance.now(),c=window.__TEST?30:300,h=window.__TEST?40:460,u=!1,d=()=>{let f=performance.now()-a;f>c+60&&!u&&(u=!0,i?.());for(let p of o){let _;if(f<c+60){let g=Ct((f-p.d*c*.45)/(c*.6));_=1-Math.pow(1-g,3)}else{let g=Ct((f-c-120-(1-p.d)*h*.35)/(h*.65));_=1-g*g}let m=f>c?(f-c)*.05:0;p.e.style.transform=`translate(${Math.cos(p.a)*m*p.d*6}px,${-m*(1+p.s)}px) scale(${_})`}f<c+h+180?requestAnimationFrame(d):(e.remove(),l())};d()})}var QS=bt("cross"),Kf=(i,e)=>{QS.className="cross"+(i?" on":"")+(e?" hot":"")},il=bt("stick","<i></i>");il.style.display="none";var sl=bt("grab","");sl.style.display="none";var R0={lace:{title:"Lady's Lace",latin:"Simplex daucoides",text:"White lace heads, and in the middle of each a single dark floret, like a drop of blood. Leaves finely cut. Stem hairy, never spotted. Leaf, cool and dry: binds a wound. The flower clears the head. Boil the flowers hard for the clearest draught."},lace2:{title:"her cousin, Widow's Lace",latin:"",text:"No dark heart in the flower. The stem is spotted purple. It brings sleep, and it does not care whether you wake. Never give it to a child."},sage:{title:"Moon Sage",latin:"Simplex lunaria",text:"Silver leaves, soft as a mouse. Violet spikes in high summer. Soothes, gently warmed. Colder, and pushed further, it gives sleep. The flowers more than the leaves."},sage2:{title:"Grave Sage",latin:"",text:"Narrower leaves, bluer. Grows where Moon Sage would. Hot and dry where its cousin is cool. Makes the timid bold. Some say it brings dreams of the dead. I never had them."},bell:{title:"Fever Bell",latin:"Simplex febrifuga",text:"Bells of orange in threes, five-lobed. Leaves toothed. The flower warms the blood. The leaf, hot and dry, sweats a fever out. The root wakes the tired, boiled long."},bell2:{title:"False Bell",latin:"",text:"Six lobes to the bell, and the teeth on the leaf finer. Burns the throat. Courage of a kind, the kind that ends in a fight. Count the lobes."},lion:{title:"Lion's Tongue",latin:"Simplex leonina",text:"Red tubes with orange lips, six to a head. Narrow leaves, wavy at the edge. Brown stem. Hot and dry. The flower makes the timid bold, and there's no harm in it that I know of."},lion2:{title:"Wolf's Tongue",latin:"",text:"Five tubes, darker, and the leaf broader and plain. The seed men mix them up. It does the opposite of what you want: a soldier who takes it sleeps at his post."},ramsons:{title:"Bear's Garlic",latin:"Simplex ursina",text:"Wild, under the hedge in the lane. Broad bright leaves and starry white heads. A hot, clean simple. The bulb is strongest."},ramsons2:{title:"her shadow, May Lily",latin:"",text:"Grows in the same shade. Leaves a shade darker, flowers little bells. It sets the heart racing, and then it stops it."},knit:{title:"Knitbone",latin:"Simplex symphytum",text:"Big rough leaves, hairy stem, purple bells hanging. Binds a wound and knits a bone. The root strongest, but go easy with it."},knit2:{title:"and Foxbane",latin:"",text:"Before it flowers you will not tell its leaves from Knitbone's unless you look close. Smoother. It stops hearts. Smell them."},cham:{title:"Mother's Daisy",latin:"Simplex chamaemelum",text:"Little white daisies on feathery leaves. Smells of apples. The flowers soothe, gently enough for a baby."},cham2:{title:"Stinking Mayweed",latin:"",text:"The same daisies, near enough, and it stinks. A little cleansing in it and a little harm. Nobody picks it twice."},mint:{title:"Brookmint",latin:"Simplex aquatica",text:"Square stem, purplish, toothed leaves, lilac spikes. Crush it and your head clears. Cold and dry: clarity, and a little binding. Push a fresh sprig into a pot and it roots, like the sages."},mint2:{title:"and Dumbmint",latin:"",text:"Just the same to look at. It smells of nothing, and it makes you drowsy, and a little sick. That is how you tell."},crocus:{title:"Saffron Crocus",latin:"Simplex crocata",text:"Lilac cups on white stems, and grassy leaves. Three long red threads hang from each cup: that is the saffron. Hot and wet. It gladdens the heart and warms the blood. Dear to buy; the pedlar has it."},crocus2:{title:"and the Naked Lady",latin:"",text:"The same cups, a little pinker, and no red threads in them: only yellow stamens. Broader leaves. It eases the gout in a careful hand. In a careless one it kills, slowly, over days. Look in the cup before you pay."},cap:{title:"Meadow Cap",latin:"Simplex campestris",text:"Up overnight in wet grass, in the fields and by the river, after autumn rain, and gone in a day. Pink gills going brown, a skirt on the stalk. A broth of them builds up the weak. Hot and wet."},cap2:{title:"and the White Angel",latin:"",text:"White all over, and the gills stay white. Dig one up: there is a cup at its foot, like the shell of the egg it hatched from. It smells pleasant enough. One cap kills a grown man, and there is little to be done after."}};var C0=R0,Qe={sage:{name:"Moon Sage",part:"leaf",v:[-1.12,1],move:"drift",col:"#8fb89f",dye:"#7fc4b4",seed:2,grow:2},bell:{name:"Fever Bell",part:"flower",v:[1.15,1],move:"hop",col:"#f2a23a",dye:"#f0a640",seed:2,grow:2},knit:{name:"Knitbone",part:"leaf",v:[-.95,-1.02],move:"crawl",col:"#5d8c4a",dye:"#7fa860",seed:3,grow:2},lion:{name:"Lion's Tongue",part:"flower",v:[2.15,-1.6],move:"leap",col:"#e0512f",dye:"#e8653a",seed:4,grow:3},cham:{name:"Mother's Daisy",part:"flower",v:[-.55,.6],move:"drift",col:"#fbf3d8",dye:"#f0e08a",seed:2,grow:2},mint:{name:"Brookmint",part:"leaf",v:[-1.65,-1.45],move:"spiral",col:"#3f8a5e",dye:"#7fd0a0",seed:3,grow:2},lace:{name:"Lady's Lace",part:"flower",v:[-2,-1.75],move:"flutter",col:"#f6f0dd",dye:"#e9e4c0",seed:4,grow:3},crocus:{name:"Saffron Crocus",part:"flower",v:[1.95,1.65],move:"arc",col:"#a56fd6",dye:"#f0a020",seed:6,grow:3},ramsons:{name:"Bear's Garlic",part:"leaf",v:[1.05,-.95],move:"burst",col:"#6fb052",dye:"#c9dc9a",wild:!0},cap:{name:"Meadow Cap",part:"cap",v:[1.45,1.95],move:"hop",col:"#b98a62",dye:"#c08a5a",wild:!0},willow:{name:"Willow Bark",part:"bark",v:[-.3,-1.15],move:"crawl",col:"#7a5a42",dye:"#b0845a",wild:!0}},Hn={soothing:{p:[-1.05,1],ring:0,col:"#7fe0cf",word:"Soothing",sigil:"moonwave"},sleep:{p:[-2.05,1.75],ring:1,col:"#a79bff",word:"Sleep",sigil:"moon"},warming:{p:[1.05,1],ring:0,col:"#ffb04f",word:"Warming",sigil:"flame"},vigour:{p:[2.05,1.75],ring:1,col:"#c9f25a",word:"Vigour",sigil:"sun"},binding:{p:[-1.05,-1],ring:0,col:"#8fd268",word:"Binding",sigil:"knot"},clarity:{p:[-2.05,-1.75],ring:1,col:"#fff0a0",word:"Clarity",sigil:"eye"},cleansing:{p:[1.05,-1],ring:0,col:"#eafaf2",word:"Cleansing",sigil:"drop"},courage:{p:[2.05,-1.75],ring:1,col:"#ff7440",word:"Courage",sigil:"claw"}},$f={soothing:{pour:"It stops shaking, and puts out new shoots.",drink:"Everything slows. Even the lines."},sleep:{pour:"It folds itself up. Tomorrow there will be twice as much.",drink:"The walls begin to breathe."},warming:{pour:"It steams, and grows a hand's breadth.",drink:"You could light a room."},vigour:{pour:"It comes ripe all at once, with a sound like knuckles.",drink:"Your legs would like to run."},binding:{pour:"The stem knits thick as a wrist. It will carry more from now on.",drink:"The ink sets hard and black."},clarity:{pour:"It drops its seed into your palm.",drink:"So that is what colour it all was."},cleansing:{pour:"The rot runs off it like water.",drink:"The page wipes itself clean."},courage:{pour:"It has teeth now. Mind your fingers.",drink:"You can hear your own heart."}},rl=["garden","glasshouse","workshop","shop","lane"],ol={garden:[-28.4,-17.1],glasshouse:[-17.1,-5.7],workshop:[-5.7,5.7],shop:[5.7,17.1],lane:[17.1,32.6]},I0={garden:"Garden",glasshouse:"Glasshouse",workshop:"Workshop",shop:"Stillroom",lane:"The wood"};var kh=class{constructor(){this.pos=q(),this.yaw=0,this.pitch=0,this.v=q(),this.path=null,this.step=0,this.bob=0,this.y=0,this.vy=0,this.root={visible:!0,add(){},position:q()},this.eye=1.72}walkTo(e,t=3.1){return this.stop(),new Promise(n=>{this.path=e.map(s=>s.clone()),this.sp=t,this.done=n})}stop(){this.path=null;let e=this.done;this.done=null,e?.(!1)}yawTo(e){return Math.atan2(-(e.x-this.pos.x),-(e.z-this.pos.z))}faceTo(e){this.ty=this.yawTo(e),this.tp=Math.atan2(e.y-this.eye,Math.hypot(e.x-this.pos.x,e.z-this.pos.z)),this.turn=.7}jump(e=3.4){this.y<=0&&(this.vy=e)}update(e){if(this.path){let s=this.path[0],r=s.x-this.pos.x,o=s.z-this.pos.z,l=Math.hypot(r,o),a=this.sp;if(l<Math.max(.07,a*e)){if(this.pos.x=s.x,this.pos.z=s.z,this.path.shift(),!this.path.length){this.path=null,this.v.set(0,0,0);let c=this.done;this.done=null,c?.(!0)}}else if(this.v.set(r/l*a,0,o/l*a),this.pos.x+=this.v.x*e,this.pos.z+=this.v.z*e,!this.nolead){let c=Math.atan2(-r,-o)-this.yaw;c=Math.atan2(Math.sin(c),Math.cos(c)),this.yaw+=c*(1-Math.exp(-5*e)),this.pitch=We(this.pitch,-.05,3,e)}}if(this.turn>0){this.turn-=e;let s=this.ty-this.yaw;s=Math.atan2(Math.sin(s),Math.cos(s));let r=1-Math.exp(-9*e);this.yaw+=s*r,this.pitch+=(this.tp-this.pitch)*r}let t=Math.hypot(this.v.x,this.v.z);this.bob=We(this.bob,Math.min(1,t/3),8,e);let n=Math.floor(this.step/Math.PI);this.step+=e*(4.4+t*1.15)*(t>.2?1:0),t>.4&&Math.floor(this.step/Math.PI)!==n&&this.y<=0&&this.onstep?.(),(this.vy||this.y>0)&&(this.y+=this.vy*e,this.vy-=11*e,this.y<=0&&(this.y=0,this.vy=0,this.dip=.1,qe("clunk",.2,.9))),this.dip=We(this.dip||0,0,8,e)}eyeAt(e){return e.set(this.pos.x+Math.cos(this.yaw)*Math.sin(this.step)*.022*this.bob,this.eye+this.y-this.dip+Math.abs(Math.cos(this.step))*.045*this.bob+(this.lift||0),this.pos.z-Math.sin(this.yaw)*Math.sin(this.step)*.022*this.bob)}},Bh=class{constructor(e){this.home=e.clone(),this.root=It("crow"),this.root.position.copy(e),this.root.scale.setScalar(1.05),mt.add(this.root),this.root.traverse(t=>{t.name==="head"&&(this.head=t)}),this.yaw=Se(6),this.root.rotation.y=this.yaw,this.away=0,this.t=Se(9),this.hy=0}update(e,t){this.t+=e;let n=this.root.position,s=Math.hypot(t.x-n.x,t.z-n.z);if(this.away>0){this.away+=e;let l=this.away;n.x+=Math.sin(this.dir)*e*(3+l*2),n.z+=Math.cos(this.dir)*e*(3+l*2),n.y+=e*(2.4+Math.sin(l*14)*1.2),this.root.scale.set(1.05+.75*Math.abs(Math.sin(l*14)),1.05-.3*Math.abs(Math.sin(l*14)),1.05),this.root.rotation.y=this.dir+Math.PI,l>6&&(this.root.visible=!1),l>45&&s>9&&(this.away=0,n.copy(this.home),this.root.visible=!0,this.root.scale.setScalar(1.05));return}let r=Math.atan2(t.x-n.x,t.z-n.z)-this.root.rotation.y;r=Math.atan2(Math.sin(r),Math.cos(r)),(Math.floor(this.t*1.1)%3===0||Math.abs(r)<1.5)&&(this.want=Ct(r,-1.7,1.7)),this.hy=We(this.hy,this.want||0,16,e),this.head&&(this.head.rotation.y=this.hy,this.head.rotation.z=Math.sin(this.t*.7)>.6?.35:0),Math.abs(r)>1.9&&Math.random()<e*.5&&(this.root.rotation.y+=r*.5),s<2.3&&(this.away=.01,this.dir=Math.atan2(n.x-t.x,n.z-t.z)+Se(-.5,.5),T0(.13),qe("whoosh",.25,1.6),Tt(n,{n:5,color:"#1c1719",speed:.9,size:.09,life:1.4,grav:.6}))}},zh=class{constructor(){this.root=It("moth"),this.root.scale.setScalar(1.05),mt.add(this.root),this.p={},this.root.traverse(e=>{e.name&&(this.p[e.name]=e)}),this.pos=q(),this.t=0,this.path=null,this.at=null,this.s=0}go(e,t){this.path=e,this.at=t?t.clone():null}update(e,t){this.t+=e;let n=this.pos,s=n.x,r=n.y,o=n.z,l=2.2,a=Math.hypot(n.x-t.x,n.z-t.z);if(this.path?.length){let p=this.path[0];a<3.6||Math.hypot(p.x-t.x,p.z-t.z)<a?(s=p.x,o=p.z,r=1.5,l=3.7):(s=n.x+Math.sin(this.t*2)*.5,r=1.5,o=n.z+Math.cos(this.t*2)*.5),Math.hypot(n.x-p.x,n.z-p.z)<.5&&this.path.shift()}else this.at&&(s=this.at.x+Math.sin(this.t*2.3)*.32,r=this.at.y-.1+Math.sin(this.t*3.7)*.14,o=this.at.z+.1+Math.cos(this.t*1.9)*.32*.7,l=2.6);this.shy&&(s=this.shy.x,r=this.shy.y,o=this.shy.z,l=5);{let p=s-t.x,_=o-t.z,m=Math.hypot(p,_);if(m<1.35&&!this.shy){let g=1.35/Math.max(m,.05);s=t.x+p*g,o=t.z+_*g}}let c=q(s-n.x,r-n.y,o-n.z),h=c.length();h>.001&&n.addScaledVector(c,Math.min(1,l*e/Math.max(h,.3))),this.root.position.set(n.x+Math.sin(this.t*13)*.03,n.y+Math.sin(this.t*9)*.06,n.z+Math.cos(this.t*11)*.03);let d=Math.atan2(c.x,c.z)+Math.PI-this.root.rotation.y;d=Math.atan2(Math.sin(d),Math.cos(d)),this.root.rotation.y+=d*(1-Math.exp(-5*e)),this.root.rotation.x=.5;let f=Math.sin(this.t*34)*.95;this.p.wingL&&(this.p.wingL.rotation.z=-f),this.p.wingR&&(this.p.wingR.rotation.z=f)}};var Jf={};Fo(Jf,{Bottling:()=>cl,Brew:()=>ll,Harvest:()=>Co,Mortar:()=>al,onFacing:()=>Zf,onPlane:()=>Vh});var Hh=new Xn,Gh=new rr,N0=q();function Vh(i,e=N0){return Hh.set(q(0,1,0),-i),Gh.setFromCamera(v.ptr.n,Rt),Gh.ray.intersectPlane(Hh,e)}function Zf(i,e=N0){return Hh.set(q(0,0,1),-i),Gh.setFromCamera(v.ptr.n,Rt),Gh.ray.intersectPlane(Hh,e)}var P0=(i,e,t)=>{let n=t.x-e.x,s=t.y-e.y,r=n*n+s*s||1e-6,o=Ct(((i.x-e.x)*n+(i.y-e.y)*s)/r);return Math.hypot(i.x-e.x-n*o,i.y-e.y-s*o)},Ro=class{constructor(){this.g=new Ft,mt.add(this.g),this.t=0}leave(){mt.remove(this.g),nl(null),Eo(null),En(null)}},Co=class extends Ro{constructor(e,t,n){super(),this.plot=e,this.at=t,this.kind=e.kind,this.wild=n,this.got=0,this.combo=0,this.best=0,this.lastCut=-9,this.stun=0,this.trail=[],this.over=0,this.slips=0}enter(){let e=this.at,t=this.kind==="cap"?.3:.95;v.active?.vis&&this.fierce,this.h=t,v.view(q(e.x,e.y+t+.38,e.z+2.75),q(e.x,e.y+t*.5,e.z),44),v.focus(.5,.3),this.items=[];let n=this.plot.ripe,s=Math.min(5,1+Math.floor(v.s.day/2)+(n>5?1:0))*(v.s.day===1?.5:1)+(this.plot.fierce?2:0),r=n+Math.round(s);for(let o=0;o<r;o++){let l=o<n,a=l&&o>=n-(this.plot.twins||0),c=It("sprig_"+this.kind+(a?"2":"")),h=o*2.4+.7,u=Math.sqrt((o+.6)/r),d=Math.cos(h)*u*(this.kind==="cap"?.8:.78),f=this.kind==="cap"?.02+Math.max(0,Math.sin(h))*.15:.34+(Math.sin(h)*u*.5+.5)*(t-.1);c.position.set(e.x+d,e.y+f,e.z+.32+.25*(1-u)),c.rotation.set(.25,Se(6),-d*.75);let p=l?.92:.58;if(c.scale.setScalar(p),l||ls(c,m=>{m.live.value=0}),this.g.add(c),this.kind!=="cap"){let m=new er(q(e.x+d*.1,e.y,e.z+.05),q(e.x+d*.25,e.y+f*.75,e.z+.15),c.position.clone().add(q(0,.02,0))),g=new tt(new Ma(m,10,.014,6),this.sm=this.sm||_i({color:Qe[this.kind].col==="#fbf3d8"?"#8aa94c":"#7d9a55",live:!0}));g.castShadow=!0,this.g.add(g)}let _={o:c,ripe:l,twin:a,x:c.position.x,y:c.position.y,r:c.rotation.z,ph:Se(9),s:p,w:0};l&&(_.gl=Mi("#ffd86a",.55,.8),_.gl.position.y=.3,c.add(_.gl)),this.items.push(_)}this.basket=It("basket"),this.basket.position.set(e.x+1.05,e.y-.3,e.z+.62),this.basket.scale.setScalar(.7),this.g.add(this.basket),this.sc=It("scissors"),this.sc.scale.setScalar(.9),this.g.add(this.sc),this.fierce=!!this.plot.fierce,(v.s.day>1&&this.kind!=="cap"||this.fierce)&&(this.bee=this.fierce?It("sprig_bell"):ls(It("bee"),o=>{o.live.value=0,o.color.value.setRGB(.3,.3,.3)}),this.bee.scale.setScalar(this.fierce?1.35:1.7),this.g.add(this.bee),this.bp={a:Se(6)},this.fierce||Wt("bees_loop",.18,"sfx")),this.need=n-(this.plot.twins||0),this.tw=0,En(Qe[this.kind].name,null,[0,this.need]),Eo([{name:"Done",cls:"alt",fn:()=>this.end()}]),v.s.day===1&&nn("Hold the button and sweep the shears through the shining sprigs. Leave the ones with no colour in them.")}cut(e){let t=rt.time;if(!e.ripe){this.slips++,this.combo=0,e.gone=1,e.v=q(Se(-1,1),1,.5),bo(.11),v.shake(.08),gr("not yet",...this.scr(e)),this.plot.hurt=(this.plot.hurt||0)+1;for(let n of this.items)n.w+=Se(-.5,.5);return}this.combo=t-this.lastCut<1?this.combo+1:1,this.lastCut=t,this.best=Math.max(this.best,this.combo),this.got++,e.twin&&this.tw++,e.gone=2,e.t=0,e.from=e.o.position.clone(),e.o.remove(e.gl),qe("snip",.5,1+this.combo*.04),Wi(this.combo-1,.25),Tt(e.o.position,{n:8,color:[Qe[this.kind].col,"#ffe6a0"],speed:1.1,size:.1,life:.6,grav:1.5}),this.combo>1&&gr("\xD7"+this.combo,...this.scr(e));for(let n of this.items)n.w+=Se(-.12,.12);En(Qe[this.kind].name,null,[this.got-(this.plot.twins?this.tw:0),this.need])}scr(e){let t=Si(e.o.position);return[t.x-20,t.y-30]}update(e){this.t+=e,this.stun-=e;let t=this.at,n=Math.sin(this.t*.9)*Math.sin(this.t*.37+1),s=.05+Math.min(.16,v.s.day*.022);v.sway=n*s;let r=Zf(t.z+.5);if(r&&(this.sc.position.lerp(q(r.x+.1,r.y-.2,t.z+.8),1-Math.exp(-24*e)),this.sc.rotation.set(.3,0,.45+(v.ptr.down?Math.sin(this.t*40)*.06:0))),this.bee){this.bp.a+=e*(this.fierce?1.35:.7+.4*Math.sin(this.t));let a=this.bp.a;this.bee.position.set(t.x+Math.sin(a*1.3)*1.1,t.y+.65+Math.sin(a*2.1)*.42,t.z+.7),this.bee.rotation.set(0,a*2,Math.sin(this.t*50)*.2)}let o=v.ptr.prev,l=v.ptr.p;if(v.ptr.down&&this.stun<=0){let a=innerHeight/800;if(this.bee){let c=Si(this.bee.position);P0(c,o,l)<26*a&&(this.stun=1.1,this.combo=0,this.fierce?bo(.13):qe("hiss",.4,2),gr(this.fierce?"it bit you":"bitten",c.x,c.y),v.shake(.16),v.ptr.down=!1,Tt(this.bee.position,{n:6,color:"#ffd23c",speed:1.5,size:.08}))}if(Math.hypot(l.x-o.x,l.y-o.y)>1.5*a||v.ptr.just){for(let c of this.items)if(!c.gone){let h=Si(q(c.o.position.x,c.o.position.y+.22*c.s,c.o.position.z));P0(h,o,l)<34*a&&this.cut(c)}}r&&Math.random()<.5&&Tt(q(r.x,r.y,t.z+.7),{n:1,color:"#fff3c8",speed:.1,size:.07,life:.3,soft:2})}for(let a of this.items){let c=a.o;if(a.gone===2){a.t+=e*1.9;let h=Math.min(1,a.t),u=this.basket.position;c.position.lerpVectors(a.from,q(u.x,u.y+.4,u.z),un(h)),c.position.y+=Math.sin(h*Math.PI)*1,c.rotation.z+=e*9,h>=1&&(a.gone=3,c.visible=!1,qe("rustle1",.3,1.3),this.basket.scale.set(.77,.62,.77))}else if(a.gone===1)a.v.y-=5*e,c.position.addScaledVector(a.v,e),c.rotation.z+=e*5,c.position.y<t.y-1&&(c.visible=!1,a.gone=3);else if(!a.gone){a.w=We(a.w,0,3,e);let h=n*s*4*(a.y-t.y)+a.w*Math.sin(this.t*15);c.position.x=a.x+h*.45+Math.sin(this.t*1.4+a.ph)*.02,c.position.y=a.y+Math.cos(this.t*1.1+a.ph)*.012,c.rotation.z=a.r-h*.5,a.gl&&(a.gl.material.opacity2=.3+.3*Math.sin(this.t*3+a.ph))}}this.basket.scale.lerp(q(.7,.7,.7),1-Math.exp(-9*e)),!this.ended&&this.got-this.tw>=this.need&&(this.over+=e,this.over>.9&&this.end())}end(){if(this.ended)return;this.ended=!0;let e=this.slips===0&&this.got-this.tw===this.need&&!this.tw&&this.best>=Math.min(4,this.need),t=this.got;e&&v.s.day>1&&(t++,ds("A clean picking","one more for the basket"),bi([4,6,8])),this.plot.ripe=Math.max(0,this.plot.ripe-this.got),this.tw&&(v.s.stock.taint[this.kind]=(v.s.stock.taint[this.kind]||0)+this.tw),this.plot.twins&&(this.plot.ripe=0),t&&(v.addStock("raw",this.kind,t),this.fierce&&(v.s.stock.fierce[this.kind]=(v.s.stock.fierce[this.kind]||0)+t)),v.sway=0,Wt("bees_loop",0),v.endTask({got:t})}leave(){super.leave()}},al=class extends Ro{constructor(e,t){super(),this.kind=e,this.dried=t,this.phase=0,this.crush=0,this.powder=0,this.dust=0,this.hits=0,this.miss=0,this.combo=0}enter(){let e=this.at=Mt.workshop.A.mortar.clone();v.view(q(e.x+.02,e.y+2.2,e.z+1.5),q(e.x,e.y+.26,e.z),34),v.focus(.5,.34),v.props.mortar&&(v.props.mortar.visible=!1),v.props.pestle&&(v.props.pestle.visible=!1),this.S=1.35;let t=It("mortar");t.scale.setScalar(this.S),t.position.copy(e),this.g.add(t),this.bowl=t,this.pes=It("pestle"),this.pes.scale.setScalar(1.15),this.g.add(this.pes),this.py=1,this.pv=0,this.fl=e.y+.29*this.S,this.R=.36*this.S,this.bits=[];let n=Qe[this.kind].col;for(let r=0;r<9;r++)this.addBit(1,Se(-.2,.2),Se(-.2,.2));let s=new Ni(1,40);s.rotateX(-Math.PI/2),this.pow=new tt(s,_i({color:Qe[this.kind].dye,live:!0})),this.pow.position.set(e.x,this.fl-.03,e.z),this.pow.scale.setScalar(.01),this.g.add(this.pow),this.swirl=new tt(new to(this.R*.62,.012,6,60),Rh("#f0a828",0)),this.swirl.rotation.x=-Math.PI/2,this.swirl.position.set(e.x,this.fl+.05,e.z),this.g.add(this.swirl),En("Pound it",0),v.s.day<=2&&nn("Click to bring the pestle down on the bits. They jump, so aim!"),this.la=null}addBit(e,t,n){let s=It("sprig_"+this.kind);s.scale.setScalar(.42*e*this.S),s.position.set(this.at.x+t,this.fl+.1,this.at.z+n),s.rotation.set(Se(1.2,1.9),Se(6),Se(6)),this.g.add(s),this.bits.push({o:s,s:e,v:q(0,Se(.5,1.4),0),spin:Se(-4,4),hop:Se(.8,2.5)})}slam(){if(this.py<.5||this.falling)return;this.falling=!0;let e=Vh(this.fl+.1);this.tx=e?e.x:this.at.x,this.tz=e?e.z:this.at.z}impact(){let e=0,t=this.pes.position.x,n=this.pes.position.z;for(let s of[...this.bits]){let r=Math.hypot(s.o.position.x-t,s.o.position.z-n);if(r<.2*this.S&&s.o.position.y<this.fl+.3){if(e++,this.g.remove(s.o),this.bits.splice(this.bits.indexOf(s),1),this.crush+=s.s>.8?.034:s.s>.5?.03:.026,s.s>.5)for(let o=0;o<2;o++){this.addBit(s.s*.68,t-this.at.x+Se(-.1,.1),n-this.at.z+Se(-.1,.1));let l=this.bits.at(-1),a=Se(6.3);l.v.set(Math.cos(a)*Se(.5,1.1),Se(1,2),Math.sin(a)*Se(.5,1.1))}}else s.v.y+=Se(.6,1.5)*(1-r),s.v.x+=(s.o.position.x-t)*1.2,s.v.z+=(s.o.position.z-n)*1.2}if(qe(e?"crunch":"clunk",e?.6:.35,e?.9+e*.08:1.2),v.shake(e?.035:.015),this.sq=.09,e){if(this.hits++,this.combo++,Wi(Math.min(9,this.combo-1),.16+e*.03),Tt(q(t,this.fl+.1,n),{n:6+e*5,color:[Qe[this.kind].col,Qe[this.kind].dye],speed:1.2,up:.8,size:.13,life:.7,grav:1.2,alpha:.8}),e>1){let s=Si(q(t,this.fl,n));gr(e>2?"three at once!":"two!",s.x,s.y-40),this.crush+=.02*e}}else this.miss++,this.combo=0;this.crush=Math.min(1,this.crush+.004),this.pow.scale.setScalar(Math.max(.01,this.R*.75*Math.sqrt(this.crush))),(this.crush>=.72||!this.bits.length)&&this.next()}next(){if(!this.phase){this.phase=1;for(let e of this.bits)this.g.remove(e.o);this.bits=[],bi([2,4,6]),En("Grind it fine",0),v.s.day<=2&&nn("Now hold, and stir in smooth circles. Too fast, and it flies out."),this.pow.scale.setScalar(this.R*.75)}}update(e){this.t+=e;let t=Vh(this.fl+.1),n=this.at,s=t?t.x:n.x,r=t?t.z:n.z,o=Math.hypot(s-n.x,r-n.z),l=this.R*.72;o>l&&(s=n.x+(s-n.x)*l/o,r=n.z+(r-n.z)*l/o);let a=this.pes.position;if(this.phase){let c=v.ptr.down;a.x=We(a.x,s,16,e),a.z=We(a.z,r,16,e),a.y=We(a.y,this.fl+(c?-.02:.25),14,e),this.pes.rotation.set(.3+(a.z-n.z)*.5,0,-.3+(a.x-n.x)*.5);let h=Math.atan2(a.z-n.z,a.x-n.x),u=Math.hypot(a.x-n.x,a.z-n.z),d=0;if(c&&this.la!==null&&u>.06){let _=h-this.la;_=Math.atan2(Math.sin(_),Math.cos(_)),d=_/Math.max(e,.004)}this.la=h,this.w=We(this.w||0,d,5,e);let f=Math.abs(this.w),p=f>2.2&&f<9.5;if(c&&f>1&&(this.powder+=e*(p?.24:.07),f>12?(this.dust+=e,Math.random()<.5&&Tt(q(a.x,this.fl+.15,a.z),{n:3,color:Qe[this.kind].dye,speed:2,up:1.2,size:.12,life:.8,grav:2,alpha:.7})):p&&Math.random()<.3&&Tt(q(a.x,this.fl+.1,a.z),{n:1,color:"#ffe08a",speed:.3,up:.5,size:.08,life:.7,soft:2})),this.swirl.material.opacity2=We(this.swirl.material.opacity2,c&&p?.9:.22,6,e),this.pow.rotation.y-=this.w*e*.6,Wt("grind_loop",c&&f>1?.5:0,"sfx"),En("Grind it fine",this.powder),this.powder>=1&&!this.ended){this.ended=!0,Wt("grind_loop",0);let m=Ct(1.06-this.miss*.02-this.dust*.12,.8,1.06)>.97;ds(m?"Fine as flour":"Ground",Qe[this.kind].name),bi(m?[4,6,8,9]:[2,4,6]),Tt(q(n.x,this.fl+.3,n.z),{n:26,color:[Qe[this.kind].dye,"#ffe9b0"],speed:1.3,up:1,size:.12,life:1,grav:.8}),setTimeout(()=>v.endTask({kind:this.kind,dried:this.dried,q:m?1:.92}),window.__TEST?200:1100)}}else{v.ptr.just&&this.slam(),this.falling?(this.pv+=60*e,this.py-=this.pv*e,a.x=We(a.x,Ct(this.tx,n.x-l,n.x+l),40,e),a.z=We(a.z,Ct(this.tz,n.z-l,n.z+l),40,e),this.py<=.02&&(this.py=.02,this.falling=!1,this.pv=0,a.x=Ct(this.tx,n.x-l,n.x+l),a.z=Ct(this.tz,n.z-l,n.z+l),this.impact())):(this.py=We(this.py,.62,9,e),a.x=We(a.x,s,18,e),a.z=We(a.z,r,18,e)),a.y=this.fl+this.py,this.pes.rotation.set(.22,0,-.28+(a.x-n.x)*.3);for(let c of this.bits){if(c.hop-=e,c.hop<0){c.hop=Se(1.2,3.2);let p=Se(6.3),_=Se(.2,.75)*(.5+Math.min(1,v.s.day*.2));c.v.set(Math.cos(p)*_,Se(1,1.8),Math.sin(p)*_)}c.v.y-=7*e,c.o.position.addScaledVector(c.v,e);let h=this.fl+.03;c.o.position.y<h?(c.o.position.y=h,c.v.multiplyScalar(.3),c.v.y=0):c.o.rotation.y+=c.spin*e;let u=c.o.position.x-n.x,d=c.o.position.z-n.z,f=Math.hypot(u,d);f>this.R*.82&&(c.o.position.x=n.x+u/f*this.R*.82,c.o.position.z=n.z+d/f*this.R*.82,c.v.x*=-.4,c.v.z*=-.4)}En("Pound it",this.crush/.72)}this.sq=We(this.sq||0,0,10,e),this.bowl.scale.set(this.S*(1+this.sq*.4),this.S*(1-this.sq),this.S*(1+this.sq*.4))}leave(){super.leave(),Wt("grind_loop",0);for(let e of["mortar","pestle"])v.props[e]&&(v.props[e].visible=!0)}},t1=(()=>{let i=new Qr;for(let t=0;t<8;t++){let n=t*Math.PI/4,s=t%2?.014:.038;i[t?"lineTo":"moveTo"](Math.cos(n)*s,Math.sin(n)*s)}let e=new xa(i,{depth:.008,bevelEnabled:!1});return e.rotateX(-Math.PI/2),e})(),dn=3.05,n1=.52;function L0(i){let e=document.createElement("canvas");e.width=e.height=1024;let t=e.getContext("2d"),n=r=>512+r/dn*512;t.lineCap=t.lineJoin="round";for(let r in Hn){let o=Hn[r],l=n(o.p[0]),a=n(-o.p[1]);t.save(),t.translate(l,a);let c=i[r];if(t.strokeStyle=t.fillStyle=c?"#f00":"#0f0",t.lineWidth=7,!c){t.lineWidth=5,t.beginPath();for(let d=0;d<15;d+=.2){let f=6+d*3;t.lineTo(Math.cos(d)*f,Math.sin(d)*f)}t.stroke(),t.restore();continue}let h=(...d)=>{t.beginPath(),d.forEach((f,p)=>p?t.lineTo(...f):t.moveTo(...f)),t.stroke()},u=(d,f,p,_=0,m=7)=>{t.beginPath(),t.arc(d,f,p,_,m),t.stroke()};switch(t.translate(0,-8),o.sigil){case"moonwave":u(-4,-10,19,.6,4.9);for(let d of[16,30]){t.beginPath();for(let f=-34;f<=34;f+=4)t.lineTo(f,d+Math.sin(f*.19)*5);t.stroke()}break;case"moon":t.beginPath(),t.arc(0,0,32,.9,5.1),t.arc(14,-5,25,4.75,1.25,!0),t.closePath(),t.stroke(),u(26,-20,2);break;case"flame":t.beginPath(),t.moveTo(0,-36),t.bezierCurveTo(34,-4,28,32,0,32),t.bezierCurveTo(-28,32,-30,2,-10,-12),t.bezierCurveTo(-8,0,2,-4,0,-36),t.stroke();break;case"sun":u(0,0,15);for(let d=0;d<8;d++){let f=d*Math.PI/4;h([Math.cos(f)*23,Math.sin(f)*23],[Math.cos(f)*35,Math.sin(f)*35])}break;case"knot":u(-12,0,19),u(12,0,19),h([0,-32],[0,32]);break;case"eye":t.beginPath(),t.moveTo(-36,0),t.quadraticCurveTo(0,-36,36,0),t.quadraticCurveTo(0,36,-36,0),t.stroke(),u(0,0,9);break;case"drop":t.beginPath(),t.moveTo(0,-34),t.bezierCurveTo(10,-10,26,2,24,14),t.arc(0,12,24,0,Math.PI),t.bezierCurveTo(-26,2,-10,-10,0,-34),t.stroke();break;case"claw":for(let d of[-1,0,1])t.beginPath(),t.moveTo(d*17-6,-32),t.quadraticCurveTo(d*17+9,0,d*17-4,32),t.stroke();break}t.translate(0,8),t.font="700 40px Caveat",t.textAlign="center",t.fillText(o.word,0,62),t.restore()}let s=new js(e);return s.anisotropy=4,s.flipY=!0,s}var i1=`in vec2 v; uniform float t, spin, wake, boil; uniform vec3 dye, wakeCol; uniform sampler2D map; uniform vec2 wisp, stir; uniform vec4 pools[8]; uniform vec3 cols[8]; uniform vec4 rip[6]; uniform float stirK;
float N(vec2 p){ return n3(vec3(p, 3.7)); } float fb(vec2 p){ return N(p)*.55+N(p*2.03+3.)*.28+N(p*4.1+7.)*.17; }
void main(){ vec2 p = v; float r = length(p) / 3.05; if (r > 1.) discard; float a = spin * (1. - r * .75); mat2 R = mat2(cos(a), -sin(a), sin(a), cos(a)); vec2 q = R * p; vec2 w = vec2(fb(q * 1.1 + t * .06), fb(q * 1.1 + 9. - t * .05)) - .5;
 vec2 off = w * .16; float ring = 0.; for (int i = 0; i < 6; i++) { float d = length(p - rip[i].xy), e = d - rip[i].z * 2.1; float k = sin(e * 13.) * exp(-e * e * 9.) * rip[i].w; off += normalize(p - rip[i].xy + 1e-4) * k * .07; ring += k; }
 float sd = length(p - stir); off += (p - stir) * exp(-sd * sd * 3.) * stirK * .16; float f = fb(q * 1.25 + w * 2.4 + t * .03);
 // four humours, printed flat: hot, cold, wet, dry
 vec2 m = p + w * 1.1; vec3 hot = vec3(.96, .56, .27), cold = vec3(.36, .62, .84), wet = vec3(.36, .76, .60), dry = vec3(.76, .56, .74); float ang = atan(m.y, m.x); vec3 zone = abs(m.x) > abs(m.y) ? (m.x > 0. ? hot : cold) : (m.y > 0. ? wet : dry); float str = smoothstep(.15, 2.6, length(m)); vec3 c = mix(dye * 1.02, zone, .28 + .5 * str); c = mix(c, vec3(1., .97, .88), .16); float band = floor(f * 5.) / 5.; c *= .84 + .36 * band; float inkv = 0.;
 // the water's grain: long cuts that follow the swirl
 float lines = cut(f * 2.6 + r * 1.3, .13 + .14 * smoothstep(.45, 1., r) + stirK * .03); inkv = max(inkv, lines * .85); inkv = max(inkv, smoothstep(.35, .6, abs(ring)) * .55);
 vec2 mu = (p + off * .7) / 3.05 * .5 + .5; vec4 s = texture(map, mu);
 for (int i = 0; i < 8; i++) { vec2 e = p + off * .5 - pools[i].xy; float d = length(e); if (d > .78) continue; float kn = pools[i].z, ch = pools[i].w; vec3 pc = cols[i]; float in_ = smoothstep(.53, .5, d); vec3 base_ = mix(vec3(.93, .88, .76), pc, .25 + .75 * max(kn * .55, ch)); c = mix(c, base_, in_ * (.55 + .4 * max(kn, ch))); inkv *= 1. - in_ * .75; float wo = .018 * sin(atan(e.y, e.x) * 7. + t); inkv = max(inkv, smoothstep(.026, .012, abs(d - .52 - wo)) * (.55 + .45 * kn)); float an = atan(e.x, e.y) / 6.2832 + .5; float arc = smoothstep(.055, .04, abs(d - .62)) * step(an, ch) * step(.004, ch); c = mix(c, pc * 1.15, arc); inkv = mix(inkv, 0., arc); inkv = max(inkv, smoothstep(.02, .008, abs(abs(d - .62) - .055)) * step(an, ch) * step(.004, ch)); inkv = max(inkv, s.r * in_ * .95); inkv = max(inkv, s.g * in_ * (.4 + .12 * sin(t * 1.3 + float(i)))); }
 inkv = max(inkv, s.r * .95); float wd = length(p - wisp); c = mix(c, vec3(1., .93, .62), exp(-wd * wd * 6.) * .75); inkv *= 1. - exp(-wd * wd * 9.) * .8; float wr = abs(wd - (1. - wake) * 3.2); c = mix(c, wakeCol * 1.1, clamp(wake * exp(-wd * wd * .5) * 1.4, 0., .9));
 float ra = atan(p.y - wisp.y, p.x - wisp.x); float rays = smoothstep(.55, .8, abs(fract(ra * 24. / 6.28318) - .5) * 2.) * smoothstep(.3, .36, wd) * smoothstep(.36 + wake * 1.9, .34 + wake * 1.5, wd) * step(.05, wake); inkv = max(inkv, rays);
 vec2 bc = floor(p * 4. + 40.), bf = fract(p * 4.) - .5; float hb = h1(dot(bc, vec2(1.3, 7.7))); float bt = fract(t * .6 + hb), bl = step(1. - boil * .22, h1(hb * 91. + floor(t * .6 + hb))); float bd = length(bf) - .34 * bt; inkv = max(inkv, smoothstep(.05, .02, abs(bd)) * bl * step(bt, .9)); c = mix(c, vec3(1.), smoothstep(.0, -.03, bd) * bl * .35 * step(bt, .9));
 inkv = max(inkv, smoothstep(.93, 1., r) * .9); inkv = max(inkv, cut(r * 9., smoothstep(.8, 1., r) * .7)); lay(c * uLiveK, clamp(inkv, 0., 1.), vec3(0., 1., 0.), .77); }`,ll=class extends Ro{constructor(){super(),this.H={x:0,y:0},this.W={x:0,y:0,vx:0,vy:0},this.paths=[],this.dots=[],this.glints=[],this.murk=[],this.shine=0,this.dirt=0,this.used=[],this.virt={},this.charge={},this.dye=Pn("#79b8a4"),this.dyeT=this.dye.clone(),this.spin=0,this.sv=0,this.boil=.5,this.rip=0,this.lock=0,this.waters=0,this.gusts=0,this.tot=0}world(e,t=0){return q(this.c.x+e.x/dn*this.R,this.y+t,this.c.z-e.y/dn*this.R)}enter(){let e=this.c=Mt.workshop.A.cauldron.clone(),t=v.POT;this.R=.775*t,this.y=e.y+1.33*t,v.view(q(e.x,this.y+2.75,e.z+1),q(e.x,this.y-.02,e.z+.02),35),v.focus(.5,.5),v.props.brew&&(v.props.brew.visible=!1);let n=this.u={t:{value:0},spin:{value:0},wake:{value:0},boil:{value:.5},dye:{value:this.dye},wakeCol:{value:Pn("#fff")},map:{value:L0(v.s.known)},wisp:{value:new ne},stir:{value:new ne(9,9)},stirK:{value:0},rip:{value:Array.from({length:6},()=>new st(0,0,9,0))},pools:{value:[]},cols:{value:[]}};for(let l in Hn)n.pools.value.push(new st(...Hn[l].p,v.s.known[l]?1:0,0)),n.cols.value.push(Pn(Hn[l].col)),this.charge[l]=0;let s=new On(2*this.R,2*this.R,1,1);this.disc=new tt(s,gn({u:n,f:i1,v:`out vec2 v; void main(){ v = (uv - .5) * ${(2*dn).toFixed(3)}; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`})),this.disc.rotation.x=-Math.PI/2,this.disc.position.set(e.x,this.y,e.z),this.g.add(this.disc);let r=this.wisp=new Ft,o=this.wb=new tt(new Di(.062,24,18),Is("#fff3c4",1.02));r.add(o),this.eyes=new Ft;for(let l of[-1,1]){let a=new tt(new Di(.0125,10,8),Is("#1c1410"));a.position.set(l*.021,.057,-.004),a.scale.set(1,.6,1.5),this.eyes.add(a)}r.add(this.eyes),this.wg=Mi("#d9f29a",.56,1.2),this.wg.position.y=.05,r.add(this.wg);{let l=this.sk=ls(It("skull"),a=>{a.live.value=1,a.color.value.setRGB(1.02,1.05,.9)});l.scale.setScalar(.46),l.rotation.x=-Math.PI/2+.25,l.position.set(0,.005,.075),r.add(l),o.visible=!1,this.eyes.visible=!1}this.g.add(r),this.lad=It("ladle"),this.lad.scale.setScalar(.5),this.g.add(this.lad),this.dotM=new Li(new Ni(.0105,10).rotateX(-Math.PI/2),Is("#2a1c18"),60),this.dotM.count=0,this.dotM.frustumCulled=!1,this.dotM.renderOrder=3,this.g.add(this.dotM),Wt("simmer_loop",.4,"sfx"),this.menu(),v.s.day<=1&&nn("Drop the ground sage into the pot, and watch where it carries the little skull."),this.ripple(0,0,1)}ripple(e,t,n=1){this.u.rip.value[this.rip=(this.rip+1)%6].set(e,t,0,n)}menu(){let e=[],t=v.s.stock.ground,n={};for(let o of t){let l=o.kind+(o.dried?"+":"");(n[l]=n[l]||[]).push(o)}for(let o in n){let l=n[o][0],a=v.s.tried[o];e.push({img:v.thumbOf(l.kind),name:Qe[l.kind].name,sub:`${n[o].length} pinch${n[o].length>1?"es":""}${l.dried?", dried":""}`,beck:v.s.day===1&&!this.used.length,fn:()=>this.dose(l)})}let s=nl(e);s&&[...s.children].forEach((o,l)=>{let a=Object.keys(n)[l],c=n[a][0];o.onpointerenter=()=>this.preview=v.s.tried[a]?c:null,o.onpointerleave=()=>this.preview=null});let r=Object.keys(this.virt).length;Eo([{name:this.used.length?"Tip it out":"Leave it",cls:"alt",fn:()=>this.quit()},v.s.un.water&&{name:"Well water",cls:"alt",off:this.waters>=3||this.paths.length,fn:()=>this.water()},v.s.un.bellows&&{name:"Bellows",cls:"alt",off:this.gusts>=4||this.paths.length,fn:()=>this.gust()},r?{name:"Bottle it",cls:"hot"+(v.s.day===1?" beck":""),fn:()=>this.finish()}:null]),En(null),En("Strength",null,[Math.min(6,this.shine),6])}shape(e,t,n){let s=Math.hypot(t[0],t[1]),r=t[0]/s,o=t[1]/s,l=-o,a=r,c=n,h=0;switch(Qe[e].move){case"drift":c=un(n),h=Math.sin(n*Math.PI*2)*.2;break;case"hop":{let d=Math.min(2,Math.floor(n*3)),f=n*3-d;c=(d+un(Ct(f*2.2)))/3,h=Math.sin(Ct(f*2.2)*Math.PI)*.2*(d%2?-1:1);break}case"leap":c=n<.45?1.16*Math.sin(n/.45*Math.PI/2):zn(1.16,1,un((n-.45)/.55));break;case"spiral":c=un(n),h=Math.sin(n*Math.PI*4)*.34*(1-n*.4),c+=(Math.cos(n*Math.PI*4)-1)*.11*(1-n);break;case"arc":c=un(n),h=Math.sin(n*Math.PI)*.72;break;case"flutter":c=n,h=Math.sin(n*Math.PI*9)*.15;break;case"burst":c=1-Math.pow(1-n,4);break;default:c=n}return{x:r*s*c+l*h,y:o*s*c+a*h}}vec(e){let t=Qe[e.kind],n=e.q*(e.dried?1.55:1);return[t.v[0]*n,t.v[1]*n]}dose(e){if(this.paths.length||this.lock>0){Ln("Let it settle first");return}let t=v.s.stock.ground,n=t.indexOf(e);if(n<0)return;t.splice(n,1);let s=this.vec(e);if(this.used.push(e.kind),this.herbs=(this.herbs||0)+1,this.used.length>1&&!this.quarrel&&[["sage","bell"],["lion","mint"],["cham","cap"],["knit","ramsons"],["lace","crocus"]].some(h=>h.every(u=>this.used.includes(u)))){this.quarrel=1,this.sv=7,this.boil=2,qe("fizz",.7),v.shake(.12),ds("They quarrel","the whole pot turns");for(let h=0;h<5;h++){let u=h*1.26;this.addGlint(Math.cos(u)*1.9,Math.sin(u)*1.9,12,.4+h*.15)}}e.twin&&(this.bane=(this.bane||0)+1),v.s.tried[e.kind+(e.dried?"+":"")]=1,this.preview=null;let r=this.world(this.H,0);qe("plop",.6),this.ripple(this.H.x,this.H.y,1.3),Tt(r,{n:26,color:[Qe[e.kind].col,Qe[e.kind].dye],speed:.9,up:.7,size:.1,life:.9,grav:1.4}),this.dyeT.lerp(Pn(Qe[e.kind].dye),this.herbs===1?.85:.45);let o=Qe[e.kind].move,l={leap:2,burst:2.2,hop:4.4,drift:5,spiral:5.6,arc:5,flutter:4.4}[o]||4.8;if(this.paths.push({kind:e.kind,v:s,x0:this.H.x,y0:this.H.y,t:0,dur:l}),o==="burst")for(let h of this.murk)h.vx+=Se(-2,2),h.vy+=Se(-2,2);let a=4;for(let h=0;h<a;h++){let u=this.shape(e.kind,s,(h+.8)/(a+.3)),d=Math.hypot(...s),f=(h%2?1:-1)*Se(.28,.62),p=this.H.x+u.x-s[1]/d*f,_=this.H.y+u.y+s[0]/d*f;Math.hypot(p,_)<dn*.88&&this.addGlint(p,_,l+Se(4,7),h*.22)}let c=v.s.day<=1?1:Math.min(4,1+Math.floor(v.s.day/3)+(this.herbs>2?1:0));for(let h=0;h<c;h++){let u=this.shape(e.kind,s,Se(.35,.9)),d=Se(6.3);this.addMurk(this.H.x+u.x+Math.cos(d)*.95,this.H.y+u.y+Math.sin(d)*.95)}this.menu(),v.s.day===1&&this.herbs===1&&nn("Stir: drag through the brew to push the skull about. Gold stars make it strong. The dark thing makes it cloudy.")}addGlint(e,t,n,s){let r=new Ft,o=Mi("#ffc93a",.22,1.2);r.add(o);let l=new tt(t1,Is("#ffc326",1.05));r.add(l),r.scale.setScalar(.01),this.g.add(r),this.glints.push({g:r,st:l,x:e,y:t,life:n,dl:s,a:Se(6),k:0})}addMurk(e,t){let n=Math.hypot(e,t);n>dn*.85&&(e*=dn*.85/n,t*=dn*.85/n);let s=new Ft,r=_i({color:"#5b3a63",live:!0});for(let o=0;o<6;o++){let l=o*1.1,a=new tt(new Di(Se(.026,.042),12,9),r);a.position.set(Math.cos(l)*.033*(o?1:0),0,Math.sin(l)*.033*(o?1:0)),a.scale.y=.6,s.add(a)}for(let o of[-1,1]){let l=new tt(new Di(.009,8,6),Is("#e9ff9a"));l.position.set(o*.018,.03,.006),s.add(l)}s.scale.setScalar(.01),this.g.add(s),this.murk.push({g:s,x:e,y:t,vx:0,vy:0,k:0,ph:Se(9)})}water(){this.waters++,qe("splash",.6),this.ripple(this.H.x,this.H.y,1.5),this.paths.push({water:!0,v:[-this.H.x*.4,-this.H.y*.4+.12],x0:this.H.x,y0:this.H.y,t:0,dur:2.4}),this.dyeT.lerp(Pn("#6fb8c0"),.25),Tt(this.world(this.H),{n:18,color:"#bfe8f0",speed:1,up:.8,size:.08,grav:2.5}),this.menu()}gust(){this.gusts++,qe("whoosh",.5,.8),this.boil=1.8,v.flare=1,this.paths.push({water:!0,v:[.42,-.1],x0:this.H.x,y0:this.H.y,t:0,dur:1.4});for(let e=0;e<3;e++)this.ripple(Se(-2,2),Se(-2,2),.8);v.shake(.03),this.menu()}update(e){this.t+=e;let t=this.u,n=this.W,s=this.H;this.lock-=e,t.t.value=this.t;for(let I of t.rip.value)I.z+=e,I.w*=Math.exp(-1.5*e);this.dye.lerp(this.dyeT,1-Math.exp(-1.3*e)),this.boil=We(this.boil,.5,.8,e),t.boil.value=this.boil,t.wake.value=We(t.wake.value,0,1.1,e);for(let I of[...this.paths]){I.t+=e/I.dur;let D=Math.min(1,I.t),k=I.water?{x:I.v[0]*un(D),y:I.v[1]*un(D)}:this.shape(I.kind,I.v,D);s.x=I.x0+k.x,s.y=I.y0+k.y;let B=Math.hypot(s.x,s.y);B>dn*.9&&(s.x*=dn*.9/B,s.y*=dn*.9/B),D>=1&&(this.paths.splice(this.paths.indexOf(I),1),this.menu(),v.s.day===1&&!this.told2&&!Object.keys(this.virt).length&&(this.told2=1,nn("Hold it inside a ring until the ring closes, and see what wakes.")))}let r=Vh(this.y+.02),o=r?(r.x-this.c.x)/this.R*dn:9,l=r?-(r.z-this.c.z)/this.R*dn:9,a=Math.hypot(o,l)<dn*.96,c=0,h=0;if(a&&v.ptr.down&&!v.ptr.ui){if(this.lp){let I=o-this.lp.x,D=l-this.lp.y,k=Math.min(9,Math.hypot(I,D)/Math.max(e,.004));c=I/Math.max(e,.004),h=D/Math.max(e,.004);let B=Math.hypot(c,h);B>7&&(c*=7/B,h*=7/B),this.sv+=(o*h-l*c)*e*.12,t.stirK.value=We(t.stirK.value,Math.min(2.4,k*.4),10,e),k>2&&Math.random()<e*7&&this.ripple(o,l,.35)}this.lp={x:o,y:l}}else this.lp=null,t.stirK.value=We(t.stirK.value,0,4,e);t.stir.value.set(o,l),this.sv=We(this.sv,0,.9,e),this.spin+=this.sv*e,t.spin.value=this.spin;let u=(I,D)=>{let k=Math.hypot(I.x-o,I.y-l),B=Math.exp(-k*k*1.1)*D;I.vx+=c*B*e,I.vy+=h*B*e,I.vx+=-I.y*this.sv*.5*e,I.vy+=I.x*this.sv*.5*e};u(n,2.5);let d=s.x-n.x,f=s.y-n.y;n.vx+=(d*4.2+Math.sin(this.t*1.7)*.16)*e,n.vy+=(f*4.2+Math.cos(this.t*1.3)*.16)*e;let p=Math.exp(-2.6*e);n.vx*=p,n.vy*=p,n.x+=n.vx*e,n.y+=n.vy*e;let _=Math.hypot(n.x-s.x,n.y-s.y),m=1.05;_>m&&(n.x=s.x+(n.x-s.x)*m/_,n.y=s.y+(n.y-s.y)*m/_);let g=Math.hypot(n.x,n.y);g>dn*.93&&(n.x*=dn*.93/g,n.y*=dn*.93/g),t.wisp.value.set(n.x,n.y);let y=this.world(n,.05+Math.sin(this.t*2.6)*.008);this.wisp.position.copy(y);let T=Math.hypot(n.vx,n.vy);if(this.wb.scale.set(1+Math.min(.35,Math.abs(n.vx)*.07),.8,1+Math.min(.35,Math.abs(n.vy)*.07)),this.eyes.position.set(Ct(n.vx*.012,-.02,.02),0,Ct(-n.vy*.012,-.02,.02)),this.sk){this.sk.rotation.z=Ct(-n.vx*.22,-.6,.6),this.sk.rotation.x=-Math.PI/2+.25+Ct(-n.vy*.16,-.4,.4);let I=.46*(this.wb.scale.y>.9?1.25:1);this.sk.scale.setScalar(We(this.sk.scale.x,I,8,e))}Math.random()<e*(7+T*12)&&Tt(y,{n:1,color:["#cfe88a","#f3f7d0"],speed:.06,size:.05,life:.9,soft:2,spread:.015});for(let I of[...this.glints]){if(I.dl>0){I.dl-=e;continue}I.life-=e,I.k=We(I.k,I.life>.4?1:0,6,e),I.a+=e;let D=Math.hypot(I.x-n.x,I.y-n.y);D<.75&&(I.x=We(I.x,n.x,2.2,e),I.y=We(I.y,n.y,2.2,e)),I.g.position.copy(this.world(I,.035+Math.sin(I.a*2.4)*.01)),I.g.scale.setScalar(I.k),I.st.rotation.y=I.a*2,D<.3&&I.k>.3?(this.shine++,Wi(this.shine+1,.26,"glass"),Tt(I.g.position,{n:12,color:"#ffd76a",speed:.8,up:.4,size:.06,life:.7,soft:2}),this.drop(this.glints,I),this.wb.scale.multiplyScalar(1.3),En("Strength",null,[Math.min(6,this.shine),6])):I.life<=0&&this.drop(this.glints,I)}for(let I of[...this.murk]){I.k=We(I.k,1,3,e),u(I,2.7);let D=Math.hypot(n.x-I.x,n.y-I.y);I.vx+=(n.x-I.x)/(D+.3)*.42*e+Math.sin(this.t+I.ph)*.3*e,I.vy+=(n.y-I.y)/(D+.3)*.42*e+Math.cos(this.t*.8+I.ph)*.3*e;let k=Math.exp(-1.6*e);I.vx*=k,I.vy*=k,I.x+=I.vx*e,I.y+=I.vy*e;let B=Math.hypot(I.x,I.y);if(I.g.position.copy(this.world(I,.02)),I.g.rotation.y=Math.sin(this.t+I.ph)*.3,I.g.scale.setScalar(I.k*(1+Math.sin(this.t*3+I.ph)*.06)),B>dn*.955){qe("fizz",.4),Tt(I.g.position,{n:14,color:["#5a3a5c","#8a6a8a"],speed:.8,up:.8,size:.12,life:.8,alpha:.7}),gr("skimmed off",Si(I.g.position).x-40,Si(I.g.position).y),this.drop(this.murk,I);continue}D<.27&&I.k>.7&&(this.dirt++,qe("thunk",.5,.7),v.shake(.06),n.vx+=(n.x-I.x)*6,n.vy+=(n.y-I.y)*6,this.dyeT.lerp(Pn("#4a3a3a"),.18),Tt(I.g.position,{n:16,color:["#3a2438","#5a4a58"],speed:.7,size:.16,life:1,alpha:.8}),this.shine>0&&this.shine--,this.menu(),this.drop(this.murk,I))}let M=0;for(let I in Hn){let D=Hn[I],k=Math.hypot(n.x-D.p[0],n.y-D.p[1]),B=this.charge[I];this.virt[I]||(k<n1&&this.used.length?(B+=e/1.9,this.hum||(this.hum=1),Math.random()<e*5&&Wi(Math.floor(B*6),.07,"glass")):B-=e*.5,B=Ct(B),B>=1&&this.awaken(I),this.charge[I]=B),t.pools.value[M].w=this.virt[I]?1:B,M++}let S=this.preview,b=new Ge,x=0,w=(I,D,k,B,K)=>{for(let G=0;G<30;G++){let Q=(G+1)/30;if(Q<K)continue;let X=this.shape(I,D,Q),ee=this.world({x:k+X.x,y:B+X.y},.012);b.makeScale(1,1,1).setPosition(ee),this.dotM.setMatrixAt(x++,b)}};if(this.paths[0]&&!this.paths[0].water){let I=this.paths[0];w(I.kind,I.v,I.x0,I.y0,I.t)}else S&&w(S.kind,this.vec(S),s.x,s.y,0);this.dotM.count=x,this.dotM.instanceMatrix.needsUpdate=!0;let L=a?o:this.lx??1.6,C=a?l:this.ly??-1.2;this.lx=We(this.lx??L,L,18,e),this.ly=We(this.ly??C,C,18,e);let U=this.world({x:this.lx,y:this.ly},v.ptr.down&&a?0:.1);this.lad.position.set(U.x,We(this.lad.position.y||U.y,U.y,14,e),U.z),this.lad.rotation.set(0,-.75+this.lx*.12,.5)}drop(e,t){this.g.remove(t.g);let n=e.indexOf(t);n>=0&&e.splice(n,1)}awaken(e){let t=Hn[e];this.virt[e]=1;let n=!v.s.known[e];v.s.known[e]=1,this.lock=.8,this.u.wake.value=1,this.u.wakeCol.value.copy(Pn(t.col));let s=Object.keys(Hn).indexOf(e);this.u.pools.value[s].z=1,this.u.map.value.dispose(),this.u.map.value=L0(v.s.known),this.wg.material.color.copy(Pn(t.col)),bi([0,4,7,9,11].map(r=>r+t.ring),.2),qe("wake",.7),this.ripple(this.W.x,this.W.y,2.2);for(let r=0;r<3;r++)Tt(this.world(this.W,.1),{n:22,color:[t.col,"#fff6d8"],speed:1.1+r*.5,up:1.1,size:.1,life:1.7,soft:2,wob:.3});v.shake(.04),ds(t.word,n?"something new wakes in the water":"wakes in the water"),v.save(),this.menu(),v.s.day===1&&nn("Soothing. Bottle it, or stir on and try for a second ring.")}quit(){this.used.length&&(qe("splash",.6),v.toastOnce("The pot is empty again.")),v.endTask(null)}finish(){if(this.ended)return;this.ended=!0;let e=this.shine>=5?3:this.shine>=2?2:1,t=Object.keys(this.virt).map(s=>Pn(Hn[s].col)),n=t.reduce((s,r)=>s.add(r),new Oe(0,0,0)).multiplyScalar(1/t.length).lerp(this.dye,.3);this.dirt&&n.lerp(Pn("#5a4a3a"),Math.min(.6,this.dirt*.2)),n.convertSRGBToLinear(),v.endTask({virt:Object.keys(this.virt),strength:e,murk:this.dirt,bane:this.bane||0,color:"#"+n.getHexString(),herbs:this.used,n:this.shine>=4?2:1})}leave(){super.leave(),Wt("simmer_loop",0),v.props.brew&&(v.props.brew.visible=!0),this.u.map.value.dispose()}},cl=class extends Ro{constructor(e){super(),this.b=e,this.phase="shape",this.i=0,this.made=[]}enter(){let e=this.at=Mt.workshop.A.board.clone();e.x+=.15,v.view(q(e.x,e.y+1.05,e.z+3),q(e.x,e.y+.72,e.z),42),v.focus(.48,.34);for(let t of["mortar","pestle","book"])v.props[t]&&(v.props[t].visible=!1);this.lad=It("ladle"),this.lad.visible=!1,this.g.add(this.lad),this.shapes()}shapes(){this.phase="shape";let e=["flask","vial","jar"].concat(v.s.day>2?["onion"]:[],v.s.day>4?["square"]:[]);this.opts=e.map((t,n)=>{let s=pr(t,this.b.color,0,{stopper:!1});return s.position.set(this.at.x+(n-(e.length-1)/2)*1.02,this.at.y,this.at.z),this.g.add(s),s}),Eo(null),nl(null),En(this.b.n>1?`Choose a bottle (${this.i+1} of ${this.b.n})`:"Choose a bottle",null)}choose(e){qe("clink",.5);for(let s of this.opts)s!==e&&this.g.remove(s);this.o=e,this.kind=e.userData.kind,this.phase="pour",this.f=0,this.fv=0,this.line=Se(.62,.84);let t=e.userData.top,n=Math.max(...fr[this.kind].filter(s=>s[1]<t*.7).map(s=>s[0]));this.mark=new tt(new to(this.radAt(this.line*t*.82)+.012,.009,8,50),Is("#f0a21e")),this.mark.rotation.x=Math.PI/2,this.mark.position.y=this.line*t*.82,e.add(this.mark),this.lad.visible=!0,this.st=new tt(new Qs(.022,.012,1,10),Ch(this.b.color)),this.st.material.uniforms.h.value=9,this.st.visible=!1,this.g.add(this.st),En("Hold to pour, let go at the gold line",null),v.s.day===1&&nn("Hold to pour. Let go when it reaches the gold line.")}radAt(e){let t=fr[this.kind];for(let n=1;n<t.length;n++)if(t[n][1]>=e){let s=t[n-1],r=t[n],o=(e-s[1])/Math.max(1e-4,r[1]-s[1]);return zn(s[0],r[0],o)}return .1}update(e){this.t+=e;let t=this.at;if(this.phase==="shape"){let s=Zf(t.z);if(this.opts.forEach((r,o)=>{let l=s&&Math.abs(s.x-r.position.x)<.48&&s.y>t.y-.1&&s.y<t.y+1.5;r.position.y=We(r.position.y,t.y+(l?.1:0),12,e),r.rotation.y+=e*(l?1.5:.2),l&&v.ptr.just&&(this.pickd=r)}),this.pickd){let r=this.pickd;this.pickd=null,this.choose(r),this.wait=.35}return}let n=this.o;if(n.position.lerp(q(t.x,t.y,t.z),1-Math.exp(-8*e)),n.rotation.y=0,this.wait-=e,this.phase==="pour"){let s=v.ptr.down&&this.wait<0,r=n.userData.top,o=q(t.x+.16,t.y+r+.42,t.z);this.lad.position.lerp(o,1-Math.exp(-10*e)),this.lad.rotation.set(0,0,We(this.lad.rotation.z,s?.62:0,10,e)),this.fv=We(this.fv,s?1:0,s?5:9,e);let l=this.f*r*.82,a=Math.max(.1,this.radAt(l));this.f+=this.fv*e*.021/(a*a+.008)*(s1[this.kind]||1),n.userData.fill(Math.min(1.12,this.f)),this.st.visible=this.fv>.15;let c=t.y+r+.4,h=t.y+l;this.st.scale.set(this.fv,c-h,this.fv),this.st.position.set(t.x,(c+h)/2,t.z),Wt("pour_loop",this.fv>.2?.5:0,"sfx"),this.fv>.3&&Math.random()<e*20&&Tt(q(t.x,h,t.z),{n:1,color:this.b.color,speed:.25,up:.3,size:.05,life:.4}),this.f>.02&&!v.ptr.down&&this.fv<.05&&this.poured(),this.f>1.08&&(qe("splash",.5),Tt(q(t.x,t.y+r,t.z),{n:20,color:this.b.color,speed:1,size:.09,grav:3}),this.poured())}else if(this.phase==="cork"){let s=this.cork;this.cy=We(this.cy,this.ct,22,e),s.position.y=this.cy,v.ptr.just&&this.wait<0&&(this.taps++,this.ct-=.11,qe("cork",.6,.9+this.taps*.12),n.scale.y=.94,Wi(this.taps*2,.16),this.taps>=3&&(this.phase="done",qe("thunk",.5),Tt(q(t.x,t.y+n.userData.top,t.z),{n:14,color:["#ffe39a",this.b.color],speed:.9,up:.4,size:.08,life:.9,soft:2}),setTimeout(()=>this.label(),window.__TEST?60:500)))}n.scale.lerp(q(1,1,1),1-Math.exp(-12*e))}poured(){let e=Math.abs(this.f-this.line);this.neat=e<.035?2:e<.1?1:0,Wt("pour_loop",0),this.st.visible=!1,this.lad.visible=!1,this.o.remove(this.mark),this.neat===2?(bi([4,6,8,11]),ds("To the line")):this.f>this.line?ds("A little over"):e>.1&&ds("A short measure"),this.phase="cork",this.cork=It("stopper_"+this.kind),this.o.add(this.cork),this.cy=.9,this.ct=.33,this.taps=0,this.wait=.25,En("Tap the cork home",null),v.s.day===1&&nn("Three taps for the cork.")}label(){En(null),nn("");let e=oi('<h2>What will you call it?</h2><p>It goes on the label, in your hand. Nothing else will tell you what is in there.</p><input maxlength="28" placeholder="your own words"><div class="row"><button class="btn">Tie it on</button></div>',{close:!1}),t=e.querySelector("input");window.__TEST||setTimeout(()=>t.focus(),60);let n=()=>{let s=t.value.trim()||v.autoName(this.b);qe("page",.4),ri();let{n:r,...o}=this.b;this.made.push({...o,shape:this.kind,neat:this.neat,label:s,day:v.s.day,id:Date.now()+this.i}),this.i++,this.i<this.b.n?(this.g.remove(this.o),this.shapes()):v.endTask(this.made)};e.querySelector(".btn").onclick=n,t.onkeydown=s=>{s.stopPropagation(),s.key==="Enter"&&n()}}leave(){super.leave(),Wt("pour_loop",0);for(let e of["mortar","pestle","book"])v.props[e]&&(v.props[e].visible=!0)}},s1={flask:1,vial:.7,jar:1,onion:1.3,square:1};var qh={};Fo(qh,{STN:()=>o1,begin:()=>op,current:()=>ip,did:()=>Gn,morning:()=>np,moth:()=>sp,nudge:()=>fs,update:()=>rp,wake:()=>hl});var tp=()=>v.s.flags=v.s.flags||{},Xh=(i,e={})=>({kind:i,stage:3,ripe:6,wet:!1,age:9,...e}),Qf={2:{un:i=>{i.pots[3]=Xh("bell")},pic:"bell",title:"Fever Bell",text:`It opened overnight, in the glasshouse. Moon Sage draws the pot toward the cool. This one pulls the other way.

The rings you have not woken yet are still asleep on the water.`},3:{un:i=>{i.un.garden=1,i.beds[1]=Xh("knit");for(let e of["cham","sage"])i.seeds[e]=(i.seeds[e]||0)+1},pic:"knit",title:"The garden beds",text:`Six beds, and something has already come up in one of them: Knitbone.

You have two seeds. Sow them, water them, and look again in a day or two. A plant left unpicked overnight often drops a seed of its own.`},4:{un:i=>{i.un.rack=1},pic:"sage",title:"The drying rack",text:`Hang three sprigs from the beam in the glasshouse and leave them the night.

A dried pinch carries the light half as far again. There are rings out at the rim that fresh leaves never reach.`},5:{un:i=>{Object.assign(i.un,{water:1,bellows:1}),i.pots[4]=i.pots[4]||Xh("lion")},pic:"lion",title:"Bellows and well water",text:`By the hearth. The bellows drive the light toward the heat. Well water brings it back toward the middle.

Lion's Tongue is ready too. It does not drift. It leaps.`},6:{un:i=>{i.un.forage=1},pic:"ramsons",title:"The wood",text:`It rained in the night. Things have come up between the stones that nobody planted, and tomorrow they will be different things.

From now on plants can take the blight. Cleansing lifts it.`},7:{un:i=>{i.un.twins=1,i.seeds.mint=(i.seeds.mint||0)+1},pic:"lace",title:"Lace, and the other lace",text:`Lady's Lace has one dark floret in the middle, like a drop of blood. Widow's Lace grows beside it and has none.

If a pinch ever carries the light somewhere it has no business going, tip the pot out.`},8:{un:i=>{i.seeds.crocus=(i.seeds.crocus||0)+1},pic:"crocus",title:"Saffron",text:`One seed, found in the bottom of a drawer.

That is everything there is to be shown. The rest you will have to find out.`}};function np(i){let e=Qf[i.day];e&&(e.un(i),i.card=i.day)}async function hl(){let i=v.s;if(i.card&&Qf[i.card]){let e=Qf[i.card];i.card=null,qe("page",.5),bi([2,4,6]),await new Promise(t=>{let n=oi(`<div style="display:flex;gap:26px;align-items:flex-start;flex-wrap:wrap"><img src="${v.thumbOf(e.pic)}" alt="" style="width:170px;height:170px;object-fit:contain"><div style="flex:1;min-width:240px"><h2>${Et(e.title)}</h2>${e.text.split(`

`).map(s=>`<p>${Et(s)}</p>`).join("")}<div class="row"><button class="btn">Get up</button></div></div></div>`,{close:!1});n.querySelector(".btn").onclick=()=>{ri(),t()}})}v.save()}var Wh=(i,e)=>{let t=v.s[i].findIndex(n=>n&&n.kind===e&&n.stage===3&&n.ripe>0&&!n.blight);return t<0?null:(i==="pots"?"p":"b")+t};function ip(){let i=v.s,e=tp(),t=i.stock.raw;if(!i.begun)return null;if(i.day===1){if(!e.moved)return{hint:v.touch?"Drag to look. Walk with the round pad. Follow the moth.":"Look with the mouse. Walk with W A S D. Follow the moth, through the house, to the glasshouse.",room:"glasshouse",id:"p2"};if(e.pour)return{room:"workshop",id:"rest",hint:"That is the whole of it: grow, grind, brew, pour. Sleep when you like. Things grow at night."};if(i.bottles.length)return{room:"glasshouse",id:"p2",hint:"It is on your shelf already. The sage you cut is sulking: look at it, and press F to pour the potion on it."};if(i.stock.ground.length)return{room:"workshop",id:"cauldron",hint:"Now the pot."};if((t.sage||0)>=3)return{room:"workshop",id:"mortar",hint:"What you pick is waiting in the workshop drawers. Grind three sprigs in the mortar, under the window."};let n=i.pots[2];return n&&n.ripe<3&&(n.ripe=5,Dn()),{room:"glasshouse",id:"p2",hint:v.room==="glasshouse"?"Moon Sage. Go up to it and press E.":"Follow the moth to the glasshouse, or press 2."}}if(i.day===2&&!e.bell)return{room:"glasshouse",id:"p3",hint:"Something new has opened in the glasshouse."};if(i.day===2&&!e.drink&&i.bottles.length>1)return{room:"shop",id:"shelf",hint:"You could always try one yourself. The bottles are in the stillroom."};if(i.day===3){if(!e.sow){let n=i.beds.findIndex(s=>!s);if(n>=0&&Object.values(i.seeds).some(s=>s>0))return{room:"garden",id:"b"+n,hint:"Sow a seed in an empty bed."}}if(!e.water){let n=i.beds.findIndex(s=>s&&s.stage<3&&!s.wet);if(n>=0)return{room:"garden",id:"b"+n,hint:"Give it some water."}}if(!e.knit){let n=Wh("beds","knit");if(n)return{room:"garden",id:n,hint:"The Knitbone is ready to pick."}}}if(i.day===4&&!e.hang){if(Object.values(t).some(s=>s>=3))return{room:"glasshouse",id:"rack",hint:"Hang three sprigs on the rack before you sleep."};let n=Wh("pots","sage")||Wh("pots","bell");if(n)return{room:"glasshouse",id:n,hint:"Pick something to hang on the drying rack."}}if(i.day===5&&!e.lion){let n=Wh("pots","lion");if(n)return{room:"glasshouse",id:n,hint:"Lion's Tongue is ready."}}if(i.day===6&&!e.forage&&v.props.forage[0])return{room:"lane",id:"f0",hint:"See what has come up in the wood."};if(i.day===7&&!e.forage7){let n=v.props.forage.findIndex(s=>s.f.kind==="lace");if(n>=0)return{room:"lane",id:"f"+n,hint:"Lace, by the graves. Look at the middle of each flower."}}return null}function Gn(i){let e=v.s,t=tp();i==="harvest"&&(e.stock.raw.bell&&(t.bell=1),e.stock.raw.knit&&(t.knit=1),e.stock.raw.lion&&(t.lion=1));for(let n of["sow","water","hang","pour","drink"])i===n&&(t[n]=1);i==="forage"&&(t.forage=1,e.day>=7&&(t.forage7=1));for(let n in e.stock.raw)e.met[n]=1;Dn(),v.log?.push(i),fs()}var ai=null,xr=null,D0="";function fs(){if(v.mode!=="title"){ai=ip();for(let i of Xi.children)i.classList.toggle("call",!!ai&&ai.room===i.dataset.r&&ai.room!==v.room);v.mode==="walk"&&nn(ai?.hint||""),U0(!0)}}var r1={workshop:()=>Mt.workshop.A.lantern.clone(),shop:()=>Mt.shop.A.lantern.clone(),lane:()=>Mt.lane.A.lantern.clone(),glasshouse:()=>q(-12,2.6,.6),garden:()=>q(-21,1.9,1)};function U0(i){let e=v.moth;if(!e||!v.s.begun)return;let t=ai?.id&&Ps(ai.room).find(s=>s.id===ai.id),n=t?t.id+t.room+v.room:"lamp"+v.room;if(n!==D0)if(D0=n,t){let s=Yh(e.pos,t.stand);e.go(s,t.at.clone().add(q(0,.12,.1)))}else e.go(null,r1[v.room]?.().add(q(0,-.25,.2)))}function sp(){ai?.id||U0()}var jf=0,ep="";function rp(i){if(jf-=i,jf<0){jf=.4;let t=tp();if(v.s.begun&&v.s.day===1&&!t.moved&&v.room!=="lane"&&(t.moved=1),v.mode==="walk"&&!v.busy&&!Nn()){let n=ip(),s=(n?n.id+n.hint:"")+v.room;s!==ep&&(ep=s,fs())}}xr||(xr=Sf("#c23a24",.4),xr.visible=!1,mt.add(xr));let e=null;v.mode==="walk"&&!Nn()&&ai?.id&&ai.room===v.room&&(e=Ps().find(t=>t.id===ai.id)),xr.visible=!!e&&Math.hypot(v.player.pos.x-e.stand.x,v.player.pos.z-e.stand.z)>1.5,e&&(xr.position.set(e.stand.x,.035,e.stand.z),xr.scale.setScalar(1+Math.sin(rt.time*3)*.08))}var o1=i=>Ps(i);async function op(){let i=v.s;i.begun=!0,i.day=1,i.hour=3,i.pots[2]=Xh("sage"),i.pots[0]={kind:"sage",stage:1,ripe:0,wet:!1,age:0},Dn(),ep="",v.save()}var dp="simples.herbal",v={props:{},plots:{},mode:"title",room:"lane",POT:.93,sway:0,flare:0,ptr:{p:{x:0,y:0},prev:{x:0,y:0},n:new ne,down:!1,just:!1},keys:{},shakeK:0,bigTask:null,cutscene:!1},fp=()=>({v:2,day:1,hour:1,stock:{raw:{},ground:[],dried:{},taint:{},fierce:{}},bottles:[],seeds:{},pots:Array.from({length:6},()=>null),beds:Array.from({length:6},()=>null),rack:Array.from({length:6},()=>null),known:{},tried:{},un:{},met:{},flags:{},forage:[],notes:"",begun:!1,made:0});v.s=fp();v.save=()=>{if(!v.noSave)try{localStorage.setItem(dp,JSON.stringify(v.s))}catch{}};v.hasSave=()=>{try{let i=JSON.parse(localStorage.getItem(dp));return i&&i.begun?i:null}catch{return null}};v.load=()=>{let i=v.hasSave();return i&&(v.s=Object.assign(fp(),i)),!!i};v.reset=()=>{v.s=fp();try{localStorage.removeItem(dp)}catch{}};var qi=i=>new Promise(e=>setTimeout(e,window.__TEST?Math.min(i,60):i));v.wait=qi;v.thumbOf=i=>Mo("sprig_"+i,It("sprig_"+i),{up:i==="cap"?1.5:1});v.bottleThumb=i=>Mo("b_"+i.shape+i.color,pr(i.shape,i.color,.75));v.shake=i=>v.shakeK=Math.max(v.shakeK,i);v.focus=(i,e)=>{v.fy=i,v.fs=e};var ap={};v.toastOnce=i=>{ap[i]&&rt.time-ap[i]<3||(ap[i]=rt.time,Ln(i))};v.addStock=(i,e,t)=>{let n=v.s.stock[i];n[e]=(n[e]||0)+t,Ln(`+${t} ${Qe[e].name}${i==="dried"?", dried":""}`,v.thumbOf(e)),v.save()};v.autoName=i=>i.virt.map(e=>Hn[e].word).join(" and ").toLowerCase();var Ls=.2,Jh=-28.6,jh=-2,xn=310,ul=29,Lo=new Uint8Array(xn*ul),cp=(i,e)=>{let t=Math.floor((i-Jh)/Ls),n=Math.floor((e-jh)/Ls);return t<0||n<0||t>=xn||n>=ul?-1:n*xn+t},No=(i,e)=>{let t=cp(i,e);return t<0||Lo[t]===1};function pp(){let e=[];for(let t in Mt)(Mt[t].A.solid||[]).forEach((n,s)=>{t==="shop"&&s===4||e.push(n)});for(let t of[-17.1,-5.7,5.7,17.1])e.push({x0:t-.15,x1:t+.15,z0:-2,z1:.72},{x0:t-.15,x1:t+.15,z0:2.98,z1:5});for(let t=0;t<ul;t++)for(let n=0;n<xn;n++){let s=Jh+(n+.5)*Ls,r=jh+(t+.5)*Ls,o=s<-28.1||s>32.6||r>(s<-17.1||s>17.1?3.25:3.3)||r<(s>17.1?-1.3:-1.35);if(!o){for(let l of e)if(s>l.x0-.34&&s<l.x1+.34&&r>l.z0-.34&&r<l.z1+.34){o=!0;break}}Lo[t*xn+n]=o?1:0}}var $h=i=>{if(!No(i.x,i.z))return q(i.x,0,i.z);let e=null,t=1e9;for(let n=0;n<ul;n++)for(let s=0;s<xn;s++)if(!Lo[n*xn+s]){let r=Jh+(s+.5)*Ls,o=jh+(n+.5)*Ls,l=(r-i.x)**2+(o-i.z)**2;l<t&&(t=l,e=q(r,0,o))}return e},O0=(i,e)=>{let t=Math.hypot(e.x-i.x,e.z-i.z),n=Math.ceil(t/.1);for(let s=1;s<n;s++)if(No(zn(i.x,e.x,s/n),zn(i.z,e.z,s/n)))return!1;return!0};function Yh(i,e){if(i=$h(i),e=$h(e),O0(i,e))return[e];let t=cp(i.x,i.z),n=cp(e.x,e.z),s=new Map([[t,0]]),r=new Map,o=[[0,t]],l=n%xn,a=Math.floor(n/xn);for(;o.length;){let p=0;for(let y=1;y<o.length;y++)o[y][0]<o[p][0]&&(p=y);let[,_]=o.splice(p,1)[0];if(_===n)break;let m=_%xn,g=Math.floor(_/xn);for(let y=-1;y<=1;y++)for(let T=-1;T<=1;T++){if(!T&&!y)continue;let M=m+T,S=g+y;if(M<0||S<0||M>=xn||S>=ul)continue;let b=S*xn+M;if(Lo[b]||T&&y&&(Lo[g*xn+M]||Lo[S*xn+m]))continue;let x=s.get(_)+(T&&y?1.414:1);x<(s.get(b)??1e9)&&(s.set(b,x),r.set(b,_),o.push([x+Math.hypot(l-M,a-S),b]))}}if(!r.has(n))return[e];let c=[e],h=n;for(;r.has(h);)h=r.get(h),c.unshift(q(Jh+(h%xn+.5)*Ls,0,jh+(Math.floor(h/xn)+.5)*Ls));let u=[],d=i,f=0;for(;f<c.length;){let p=c.length-1;for(;p>f&&!O0(d,c[p]);)p--;u.push(c[p]),d=c[p],f=p+1}return u}var Kh=i=>{for(let e of rl)if(i>=ol[e][0]&&i<ol[e][1])return e;return i<0?"garden":"lane"},a1={garden:[-18.6,1,1.35],glasshouse:[-9.4,1.7,.45],workshop:[-2.2,1.9,-.42],shop:[14.4,1.9,.75],lane:[18.9,1.8,-1.2]};v.go=async(i,e)=>{v.busy||(v.busy=!0,qf(),v.cutscene||qe("pop",.3),v.player.stop(),await Yf(()=>{let[t,n,s]=a1[i];v.player.pos.set(t,0,n),v.player.v.set(0,0,0),v.player.yaw=s,v.player.pitch=-.06,v.player.turn=0,v.enterRoom(i),v.moth.pos.set(t-Math.sin(s)*1.6,1.7,n-Math.cos(s)*1.6),v.snap=!0,e?.()}),v.busy=!1,fs())};v.enterRoom=i=>{if(v.room===i)return;v.room=i;for(let t of Xi.children)t.classList.toggle("here",t.dataset.r===i);let e=Mt[i]?.A;if(i==="workshop")Tn.a.set(.5,1.1,.75),Tn.b.copy(e.lantern);else if(i==="shop")Tn.a.copy(e.lantern),Tn.b.copy(e.candle).add(q(0,.2,.4));else if(i==="lane")Tn.a.copy(e.lantern),Tn.b.set(17.7,2.4,1.9);else{let t=(ol[i][0]+ol[i][1])/2;Tn.a.set(t-4,3.2,1),Tn.b.set(t+4,3.2,1)}Ns()};function Ns(){let i=Ja(),e=i==="night"||i==="dusk",t=v.room==="garden"||v.room==="lane";Wt("night_winter",t?e?.5:.3:.1),Wt("night",e&&t?.22:0),Wt("fire_loop",v.room==="workshop"?.5:0),Wt("simmer_loop",v.room==="workshop"&&!v.task?.16:0),Wt("rain_glass",v.room==="glasshouse"&&v.s.day%3===0?.4:0),Wt("music_pad",e?.16:.1,"music"),Ff(e?.8:.5,t?.22:.09)}var _t={p:q(24,6,18),q:new tn,f:62,vp:null,vl:null,vf:40,k:0};v.cam=_t;v.zoom=1;var Zh=q(),F0=new tn,k0=new pi(0,0,0,"YXZ"),l1=new Ge,c1=q(0,1,0),B0=new tn;v.view=(i,e,t=40)=>{_t.vp=i.clone(),_t.vl=e.clone(),_t.vf=t};v.unview=()=>{_t.vp=null};v.FOV=64;function h1(i){let e=innerWidth/innerHeight,t=v.player,n;t.eyeAt(Zh),k0.set(t.pitch,t.yaw,Math.sin(t.step)*.0035*t.bob),F0.setFromEuler(k0);let s=Zh,r=F0;if(n=v.FOV*v.zoom,_t.vp?(s=_t.vp,B0.setFromRotationMatrix(l1.lookAt(_t.vp,_t.vl,c1)),r=B0,n=e<1.5?2*Math.atan(Math.tan(_t.vf*Math.PI/360)*1.5/e)*180/Math.PI:_t.vf,_t.free=0):_t.free=Math.min(1,(_t.free||0)+i*1.6),v.snap||!_t.vp&&_t.free>=1)_t.p.copy(s),_t.q.copy(r),_t.f=v.snap?n:We(_t.f,n,10,i),v.snap&&!_t.vp&&(_t.free=1);else{let o=1-Math.exp(-(_t.vp?v.camK||4.2:4+14*_t.free)*i);_t.p.lerp(s,o),_t.q.slerp(r,o),_t.f=zn(_t.f,n,o)}v.snap=!1,Rt.position.copy(_t.p),Rt.quaternion.copy(_t.q),v.shakeK=We(v.shakeK,0,7,i),v.shakeK>.001&&Rt.position.add(q(Se(-1,1),Se(-1,1),0).multiplyScalar(v.shakeK*.6)),Math.abs(Rt.fov-_t.f)>.01&&(Rt.fov=_t.f,Rt.updateProjectionMatrix()),Rt.updateMatrixWorld()}var hp=[],u1=i=>gn({v:"out vec2 v; void main(){ v = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }",f:"in vec2 v; uniform vec3 c; void main(){ float r = length(v), a = uTime * .35 * (1. - r); vec2 p = mat2(cos(a), -sin(a), sin(a), cos(a)) * v; float f = n3(vec3(p * 5., uTime * .15)); vec3 k = c * (.9 + .28 * step(.55, f)); lay(k * uLiveK, cut(f * 4. + r * 2., .16) * .7, vec3(0., 1., 0.), .77); }",u:{c:{value:Pn(i)}}});function mp(){let i=Mt.workshop.A,e=Mt.shop.A,t=Mt.glasshouse.A,n=Mt.lane.A,s=Mt.garden.A,r=v.props,o=(c,h,u=1,d=0)=>{let f=It(c);return f.position.copy(h),f.scale.setScalar(u),f.rotation.y=d,mt.add(f),f};r.pot=o("cauldron",i.cauldron,v.POT);let l=new Ni(.77*v.POT,40);l.rotateX(-Math.PI/2),r.brewM=u1("#2fc79a"),r.brew=new tt(l,r.brewM),r.brew.position.set(i.cauldron.x,i.cauldron.y+1.33*v.POT,i.cauldron.z),mt.add(r.brew),r.fire=[];for(let c=0;c<6;c++){let h=Za(Se(.5,.8),1.35);h.position.set(i.fire.x-.5+c*.2,i.fire.y+.1,i.fire.z+Se(-.05,.28)),h.userData.s=h.scale.y,mt.add(h),r.fire.push(h)}r.fg=Mi("#ffb347",3,.7),r.fg.position.set(i.fire.x,.55,i.fire.z+.3),mt.add(r.fg),r.flames=[];let a=(c,h=.17,u=.8)=>{let d=Za(h);d.position.copy(c),mt.add(d);let f=Mi("#ffd36a",u*1.5,.8);f.position.copy(c).add(q(0,.08,0)),mt.add(f),r.flames.push([d,f,h,u])};a(i.candle1),a(i.candle2),a(i.lantern.clone().add(q(0,-.17,.02)),.2,1.3),a(e.lantern.clone().add(q(0,-.17,.02)),.2,1.3),a(e.candle),a(n.lantern.clone().add(q(0,-.16,.02)),.2,1.6),r.mortar=o("mortar",i.mortar,.82),r.pestle=o("pestle",i.mortar.clone().add(q(.02,.22,0)),.8),r.pestle.rotation.z=-.55,r.book=o("book",i.book,.92,-.05),r.bellows=o("bellows",i.bellows.clone().add(q(.35,0,.25)),.85,1.9),r.can=o("can",t.can,.85,.4);for(let c=0;c<3;c++){let h=o("pot",i.sill[c],.42),u=o("plant_"+["cham","crocus","mint"][c],i.sill[c].clone().add(q(0,.27,0)),.42);hp.push([u,c,.5])}{let c=o("plant_bell",e.showpot,1.05);hp.push([c,3,.5])}for(let[c,h]of[["pots","p"],["beds","b"]])(c==="pots"?t.pots:s.beds).forEach((u,d)=>{let f=new Ft;if(f.position.copy(u),mt.add(f),c==="pots"){let p=It("pot");p.scale.setScalar(.66),f.add(p)}v.plots[h+d]={g:f,at:u,arr:c,i:d,vis:null}});r.rack=t.rack.map(()=>null),r.shelf=[],r.seeds=[],e.seeds.forEach((c,h)=>{let u=o("sachet",c,.72,Se(-.2,.2));r.seeds.push(u)}),r.forage=[],r.crows=[[-22.3,.92,-2.02],[-25,.95,-2.02],[-27,1.9,-.9],[23,.8,-1.77],[21.4,.72,4.05],[26.6,1.02,-2.8],[30.2,.8,4.05]].map(c=>new Bh(q(...c))),r.lantern=It("lantern"),r.lantern.scale.setScalar(.3),r.lf=Za(.075,1.1),r.lantern.add(r.lf),r.lf.position.y=.16,r.lf.scale.multiplyScalar(1/.3),r.lg=Mi("#ffce6a",.5,.8),r.held=new Ft,r.held.add(r.lantern,r.lg),mt.add(r.held),r.held.visible=!1,Dn()}var d1=["sage","bell","cham","knit","lion","mint","lace","crocus","ramsons","cap","willow"];function f1(){let i=[...Mt.shop.A.frames||[],...Mt.workshop.A.frames||[]];d1.forEach((e,t)=>{if(!i[t]||!v.s.met[e]||v.props["pic_"+e])return;let n=new tt(new On(.6,.6),Nf(v.thumbOf(e)));n.position.copy(i[t]),n.rotation.y=t<(Mt.shop.A.frames||[]).length?Math.PI:Math.PI/2,n.position.add(q(0,.02,0)),mt.add(n),v.props["pic_"+e]=n})}function Dn(){Mt.shop&&_o.sprig_sage&&f1();for(let i in v.plots)p1(v.plots[i]);m1(),dl();{let i=Object.entries(v.s.seeds).flatMap(([e,t])=>Array(t).fill(e));v.props.seeds?.forEach((e,t)=>e.visible=t<i.length)}gp(),v.props.bellows&&(v.props.bellows.visible=!!v.s.un.bellows)}function p1(i){let e=v.s[i.arr][i.i],t=e?[e.kind,e.stage,e.ripe>0,e.blight,e.fierce,e.shut,e.big].join():"";if(i.sig===t||(i.sig=t,i.vis&&i.g.remove(i.vis),i.vis=null,i.gl?.forEach(a=>i.g.remove(a)),i.gl=[],!e))return;let n=new Ft,s=i.arr==="pots",r=s?.42:.02,o=e.stage,l=s?[[0,0]]:[[-.62,0],[0,.08],[.62,-.04]];for(let[a,c]of l){let h=It(o===0?"sprout":"plant_"+e.kind),u=(o===0?1.1:[0,.45,.72,e.ripe>0?.98:.82][o])*(s?.92:.8)*(e.fierce?1.25:1)*(e.big?1.12:1);if(h.scale.set(u,u*(e.shut?.6:1),u),h.position.set(a,0,c),h.rotation.y=a*4+i.i,e.blight&&ls(h,d=>{d.live.value=.12,d.bri.value=.55}),e.fierce&&ls(h,d=>{d.color.value.setRGB(1.12,.72,.72)}),n.add(h),e.fierce)for(let d=0;d<2;d++){let f=It("sprig_bell");f.scale.setScalar(.72),f.position.set(a+(d?.26:-.28),.55+d*.22,c+.16),f.rotation.set(.5,d?-.9:.9,d?-.7:.7),ls(f,p=>p.color.value.setRGB(1.1,.5,.5)),f.userData.jaw=d,n.add(f)}if(o===3&&e.ripe>0&&!e.blight){let d=Mi("#ffd34f",.5,.9);d.position.set(a+.12,r+.85*u,c+.3),i.g.add(d),i.gl.push(d)}}n.position.y=r,i.g.add(n),i.vis=n,n.rotation.order="YXZ"}function m1(){let i=Mt.glasshouse?.A;i&&v.s.rack.forEach((e,t)=>{let n=v.props.rack[t];if(n?.userData.k!==e&&(n&&mt.remove(n),v.props.rack[t]=null,e)){let s=It("bundle_"+e);s.position.copy(i.rack[t]),s.userData.k=e,mt.add(s),v.props.rack[t]=s}})}function dl(){let i=Mt.shop?.A;if(i){for(let e of v.props.shelf||[])mt.remove(e);v.props.shelf=v.s.bottles.slice(0,24).map((e,t)=>{let n=pr(e.shape,e.color,.75,{label:e.label});return n.scale.setScalar(.56),n.position.copy(i.bottles[t]),n.userData.b=e,mt.add(n),n})}}function gp(){for(let e of v.props.forage||[])mt.remove(e.g);if(v.props.forage=[],!v.s.un.forage)return;let i=Mt.lane.A;v.s.forage.forEach((e,t)=>{if(!e||!e.ripe)return;let n=new Ft,s=i.forage[e.at],r=e.kind==="cap"?1:2;for(let l=0;l<r;l++){let a=It("plant_"+e.kind);a.scale.setScalar(e.kind==="cap"?.8:.7),a.position.set(l*.42-.2,0,l*.12),a.rotation.y=l*2,n.add(a)}let o=Mi("#ffd34f",.7,.9);o.position.set(0,.8,.3),n.add(o),n.position.copy(s),mt.add(n),v.props.forage.push({g:n,f:e,gl:o})})}function Ps(i=v.room){let e=v.s,t=[],n=(l,a,c,h,u,d={})=>t.push({id:l,at:a,stand:c,label:h,act:u,room:i,...d});if(!e.begun||!Mt[i])return t;let s=Mt[i].A,r=s.stations,o=(l,a,c)=>e[l].forEach((h,u)=>{let d=v.plots[a+u],f=d.at.clone().add(q(0,c+(h?.35+.28*h.stage:0),.2)),p=r[(a==="p"?"pot":"bed")+u],_=h&&Qe[h.kind].name,m=h&&e.bottles.length?()=>M1(h,d):null;h?h.blight?n(a+u,f,p,`Pull up the blighted ${_}`,()=>y1(l,u,d),{pour:m}):h.stage===3&&h.ripe>0?n(a+u,f,p,`Pick ${_}`,()=>x1(h,d),{pour:m}):h.wet?m&&n(a+u,f,p,_,null,{pour:m}):n(a+u,f,p,`Water ${_}`,()=>_1(h,d),{pour:m}):Object.values(e.seeds).some(g=>g>0)&&n(a+u,f,p,"Sow",()=>w1(l,u))});i==="glasshouse"&&(o("pots","p",.55),e.un.rack&&n("rack",s.rack[2].clone().add(q(.4,.1,0)),q(-11.4,0,1.9),"Hang herbs to dry",T1)),i==="garden"&&e.un.garden&&o("beds","b",.4),i==="workshop"&&(n("mortar",s.mortar.clone().add(q(0,.85,0)),r.mortar,"Grind herbs",E1),n("cauldron",s.cauldron.clone().add(q(0,1.75,0)),r.cauldron,"Brew",A1),n("book",s.book.clone().add(q(0,.5,0)),r.book,"The herbal",v.openBook),(e.made||e.day>1)&&n("rest",s.bed.clone().add(q(0,.75,0)),q(3.6,0,1.75),"Sleep until morning",H0)),i==="shop"&&e.bottles.length&&n("shelf",q(s.bottles[3].x,2.45,s.bottles[3].z+.25),q(s.bottles[3].x+.2,0,-.2),"Drink something",b1),i==="lane"&&e.un.forage&&v.props.forage.forEach(({f:l,g:a},c)=>n("f"+c,a.position.clone().add(q(0,1.05,0)),a.position.clone().add(q(0,0,.75)),`Gather ${Qe[l.kind].name}`,()=>v1(l,a)));for(let l of t)l.stand=l.stand.clone(),l.stand.y=0;return t}var g1=["dawn","day","noon","dusk","night"],vr=()=>g1[Math.min(4,Math.floor(v.s.hour))];v.pass=i=>{let e=vr();v.s.hour=Math.min(4.2,v.s.hour+i),vr()!==e&&(cs(vr()),Ns(),xp()),v.save()};var xp=()=>Vf(v.s.day,vr());v.hudHour=xp;v.runTask=(i,e)=>new Promise(t=>{v.mode="task",wi(!1),yr(),nn(""),v.task=i,v.camK=4.5,i.enter(),v.endTask=n=>{v.task===i&&(v.task=null,i.leave(),v.unview(),v.camK=3.6,v.mode="walk",wi(!0),nn(""),Ns(),t(n),v.save())}});async function x1(i,e){let t=e.at.clone().add(q(0,e.arr==="pots"?.42:.02,0));v.active=e;let n=await v.runTask(new Co(i,t));v.active=null,Dn(),n?.got&&(v.pass(.3),Gn("harvest"))}async function v1(i,e){let t=await v.runTask(new Co(i,e.position.clone(),!0));gp(),t?.got&&(v.pass(.3),Qe[i.kind].seed&&Math.random()<.6&&vp(i.kind),Gn("forage"))}var vp=(i,e=1)=>{v.s.seeds[i]=(v.s.seeds[i]||0)+e,Ln(`${e>1?e+" seeds":"A seed"} of ${Qe[i].name}`,v.thumbOf(i)),v.save()};v.seed=vp;async function _1(i,e){v.mode="cut",v.player.faceTo(e.at);let t=It("can");t.scale.setScalar(.8),t.position.copy(e.at).add(q(.75,1.05,.35)),t.rotation.set(0,Math.PI,.55),mt.add(t),Wt("pour_loop",.4,"sfx");for(let n=0;n<14;n++)Tt(e.at.clone().add(q(.15,1.05,.3)),{n:5,color:["#8fb3bd","#c4d6d8"],speed:.4,size:.06,grav:5,life:.55,spread:.16}),await qi(75);Wt("pour_loop",0),mt.remove(t),i.wet=!0,e.squ=.2,Wi(3),v.mode="walk",Dn(),v.save(),Gn("water")}async function y1(i,e,t){bo(.16),v.shake(.12),Tt(t.at.clone().add(q(0,.7,.2)),{n:26,color:["#4a4038","#6b5a48","#2a2420"],speed:1.4,up:.8,size:.14,grav:3,life:1}),v.s[i][e]=null,Dn(),v.save(),Gn("pull")}async function M1(i,e){let t=await Do(`Pour what on the ${Qe[i.kind].name}?`,"The whole bottle goes. Plants take these things harder than we do.",v.s.bottles.map(a=>({v:a,img:v.bottleThumb(a),name:a.label,sub:["","mild","sound","strong"][a.strength]+(a.murk>1?", cloudy":"")})));if(!t)return;let n=v.s;n.bottles.splice(n.bottles.indexOf(t),1),dl(),v.mode="cut",nn(""),wi(!1),yr();let s=e.at.clone().add(q(0,e.arr==="pots"?1:.7,0));v.view(s.clone().add(q(.35,.75,2.2)),s.clone().add(q(0,.1,0)),46);let r=pr(t.shape,t.color,.75,{label:t.label,stopper:!1});r.scale.setScalar(.6),r.position.copy(s).add(q(.62,.55,.35)),mt.add(r),qe("uncork",.6),await qi(550),Wt("pour_loop",.4,"sfx");for(let a=0;a<1;a+=rt.dt/1.5)r.rotation.z=un(a*2)*2,r.userData.fill(.75*(1-a)),Tt(s.clone().add(q(.2,.62,.35)),{n:1,color:t.color,speed:.15,size:.07,grav:4.5,life:.6,spread:.03}),await _p();Wt("pour_loop",0),mt.remove(r),await qi(250);let o=[],l=()=>6+(i.big?3:0);if(t.bane)i.blight=!0,o.push("It turns black from the root up. That was not what the label said.");else for(let a of t.virt){o.push($f[a].pour);let c=t.strength;a==="soothing"&&(i.hurt=0,i.stage<3&&(i.stage++,i.ripe=i.stage===3?3:0),i.ripe=i.stage===3?Math.min(l(),i.ripe+1+c*2):i.ripe),a==="sleep"&&(i.shut=!0),a==="warming"&&(i.stage<3&&i.stage++,i.ripe=i.stage===3?Math.min(l(),i.ripe+2+c):0),a==="vigour"&&(i.stage=3,i.ripe=l()),a==="binding"&&(i.big=!0,i.stage<3&&i.stage++,i.stage===3&&(i.ripe=Math.min(l(),i.ripe+2))),a==="clarity"&&(delete n.stock.taint[i.kind],Qe[i.kind].seed&&vp(i.kind,1+(c>1))),a==="cleansing"&&(i.blight=!1),a==="courage"&&(i.fierce=!0,i.stage=3,i.ripe=Math.max(4,i.ripe))}e.sig=null,Dn(),e.squ=-.35,v.shake(.05),(t.virt.includes("courage")&&!t.bane||t.bane)&&bo(.14),bi(t.bane?[0,1,2]:[2,4,7,9]);for(let a of t.virt)Tt(s.clone().add(q(0,.2,.2)),{n:34,color:[Hn[a].col,"#f3ead0"],speed:1.5,up:.9,size:.12,life:1.6,soft:2,wob:.3});To(o.join(" ")),await qi(2700),To(""),v.unview(),wi(!0),v.mode="walk",v.pass(.15),Gn("pour")}async function b1(){let i=v.s,e=await Do("Drink which?","It wears off in under a minute. Probably.",i.bottles.map(t=>({v:t,img:v.bottleThumb(t),name:t.label,sub:["","mild","sound","strong"][t.strength]})));e&&(i.bottles.splice(i.bottles.indexOf(e),1),dl(),qe("uncork",.6),await qi(350),qe("sip",.8),await qi(500),To(e.bane?"Oh. Oh no.":e.virt.map(t=>$f[t].drink).join(" ")),setTimeout(()=>To(""),4200),nn(""),v.high={virt:e.bane?["sleep","courage"]:e.virt,t:26+e.strength*9,T:26+e.strength*9},bi([1,3,6]),v.save(),Gn("drink"))}function S1(i){let e=v.high,t=0,n=0,s=0,r=1.95,o=1,l=0,a=1;if(e){e.t-=i;let c=un(Math.min(1,(e.T-e.t)/1.5))*un(Math.min(1,e.t/4));for(let h of e.virt)h==="clarity"&&(t=c),h==="sleep"&&(n+=c*1.5),h==="soothing"&&(a*=1-.3*c,n+=c*.35),h==="courage"&&(s=c*.55,Math.random()<i*1.7&&qe("thunk",.35*c,.55)),h==="binding"&&(r*=1+c*1.3),h==="cleansing"&&(o=1+c*1.6),h==="warming"&&(l=c),h==="vigour"&&(a*=1+.75*c);e.t<=0&&(v.high=null)}pt.uAll.value=t,yo.woozy.value=n,yo.bleed.value=s,yo.lw.value=r,pt.uTone.value=o,v.warm=l,v.speed=a}function Do(i,e,t){return new Promise(n=>{let s=null,o=oi(`<h2>${Et(i)}</h2><p>${Et(e)}</p><div class="grid"></div>`,{onclose:()=>n(s)}).querySelector(".grid");for(let l of t){let a=bt("cell",`<img src="${l.img}" alt=""><b>${Et(l.name)}</b><small>${Et(l.sub||"")}</small>`,"button",o);a.disabled=!!l.off,a.onclick=()=>{s=l.v,qe("pop",.3),ri()}}})}v.chooser=Do;async function w1(i,e){let t=Object.entries(v.s.seeds).filter(([,r])=>r>0),n=t.length===1?t[0][0]:await Do("What will you sow?","One seed fills one bed or pot.",t.map(([r,o])=>({v:r,img:v.thumbOf(r),name:Qe[r].name,sub:`${o} seed${o>1?"s":""}`})));if(!n)return;v.s.seeds[n]--,v.s[i][e]={kind:n,stage:0,ripe:0,wet:!1,age:0};let s=v.plots[(i==="pots"?"p":"b")+e];qe("seeds",.6),Tt(s.at.clone().add(q(0,.5,.2)),{n:16,color:["#6b4a32","#8a6a48"],speed:.7,up:.7,size:.1,grav:2.5,life:.7}),Dn(),v.save(),Gn("sow")}async function T1(){let i=v.s,e=i.rack.findIndex(s=>!s);if(e<0)return Ln("The rack is full until morning");let t=Object.entries(i.stock.raw).filter(([s,r])=>r>=3&&_o["bundle_"+s]);if(!t.length)return Ln("You need three sprigs of something");let n=await Do("What will you hang up?","Three sprigs to a bunch. By morning they are dry, and twice as sure of themselves: a dried pinch carries the brew further.",t.map(([s,r])=>({v:s,img:v.thumbOf(s),name:Qe[s].name,sub:`${r} sprigs`})));n&&(i.stock.raw[n]-=3,i.rack[e]=n,qe("rustle2",.6),Wi(4),Dn(),v.save(),Gn("hang"))}async function E1(){let i=v.s.stock,e=[...Object.entries(i.raw).filter(([,u])=>u>=3).map(([u,d])=>({v:[u,!1],img:v.thumbOf(u),name:Qe[u].name,sub:`${d} sprigs`})),...Object.entries(i.dried).filter(([,u])=>u>=3).map(([u,d])=>({v:[u,!0],img:v.thumbOf(u),name:Qe[u].name,sub:`${d} dried`}))];if(!e.length){Ln("You need three sprigs of a herb first");return}let t=e.length===1?e[0].v:await Do("What goes in the mortar?","Three sprigs make one pinch.",e);if(!t)return;let[n,s]=t,r=s?i.dried:i.raw,o=r[n];r[n]-=3;let l=await v.runTask(new al(n,s));if(!l){r[n]=o;return}let a=i.taint[n]||0,c=!1;!s&&a&&Math.random()<a/o*2&&(c=!0,i.taint[n]=Math.max(0,a-3));let h=l.q;(i.fierce[n]||0)>=3&&(i.fierce[n]-=3,h*=1.3,Ln("It bit the pestle. A fierce pinch.")),i.ground.push({kind:n,dried:s,q:h,twin:c}),Ln(`A pinch of ${Qe[n].name}`,v.thumbOf(n)),v.pass(.12),Gn("grind")}async function A1(){if(!v.s.stock.ground.length){Ln("Nothing ground yet. The mortar is under the window.");return}let i=await v.runTask(new ll);if(!i){Gn("tipped");return}v.props.brewM.uniforms.c.value.copy(Pn(i.color));let e=await v.runTask(new cl(i));if(e){v.s.bottles.push(...e),v.s.made=(v.s.made||0)+e.length;for(let t of e)Ln(`${t.label}: on the stillroom shelf`,v.bottleThumb(t));dl(),v.pass(.4),Gn("bottle")}}var z0=[],_p=()=>new Promise(i=>z0.push(i));async function H0(){v.mode="cut",yr(),wi(!1),nn(""),v.player.faceTo(Mt.workshop.A.bed),await qi(300),qe("hiss",.3,.8),cs("night"),rt.lampsOff=.25,v.lant=!1,v.view(q(3.2,1.35,1.2),q(4.5,.85,3),58),Ns(),await qi(1500),qe("creak",.5,.7),await _r(1,1.6),qe("sleep",.3),Math.random()<.5&&setTimeout(()=>qe("knock",.25,.8),500);let i=v.s,e=[];i.day++;for(let s of["pots","beds"])for(let r of i[s])if(r){if(r.age++,r.blight){r.ripe=Math.max(0,r.ripe-2);continue}if(r.stage<3)(r.wet||Math.random()<.4)&&(r.stage=Math.min(3,r.stage+(Qe[r.kind].grow===2&&r.stage>0?2:1))),r.stage===3&&(r.ripe=5);else{let o=6+(r.big?3:0);r.ripe>=5&&Qe[r.kind].seed&&Math.random()<.7&&(i.seeds[r.kind]=(i.seeds[r.kind]||0)+1),r.ripe=Math.min(o+(r.shut?6:0),r.ripe+(r.wet?4:3)+(r.shut?6:0)-Math.min(2,r.hurt||0))}r.wet=!1,r.hurt=0,r.shut=!1,i.day>6&&!r.fierce&&Math.random()<.1&&(r.blight=!0,e.push(Qe[r.kind].name))}i.rack.forEach((s,r)=>{s&&(i.stock.dried[s]=(i.stock.dried[s]||0)+3,i.rack[r]=null)}),i.hour=0;let t=["ramsons","cap","willow","lace"].filter(s=>s!=="willow"&&(s!=="lace"||i.day>=7)),n=[0,1,2,3,4,5,6,7].sort(()=>Math.random()-.5);i.forage=[0,1,2,3].map(s=>{let r=s<t.length?t[s]:Ah(t);return{kind:r,at:n[s],ripe:r==="cap"?4:5,twins:r==="lace"?2:0}}),np(i),Dn(),v.save(),cs("dawn",!0),rt.lampsOff=1,v.high=null,v.unview(),v.player.pos.set(2.3,0,1.75),v.player.yaw=.75,v.player.pitch=-.03,v.room="",v.enterRoom("workshop"),v.moth.pos.set(1,1.8,.6),v.snap=!0,xp(),await qi(700),await _r(0,1.6),await hl(),e.length&&Ln(`Blight on the ${e[0]}`),v.mode="walk",wi(!0),fs()}v.night=H0;async function _r(i,e){let t=yo.fade,n=t.value;window.__TEST&&(e=.1);for(let s=0;s<1;s+=rt.dt/e)t.value=zn(n,i,un(s)),await _p();t.value=i}v.openBag=()=>{let i=v.s,e=i.stock,t=(l,a,c)=>`<div class="cell"><img src="${l}" alt=""><b>${Et(a)}</b><small>${Et(c)}</small></div>`,n={};for(let l of e.ground){let a=l.kind+(l.dried?"+":"");n[a]=(n[a]||0)+1}let s=[...Object.entries(e.raw).filter(([,l])=>l>0).map(([l,a])=>t(v.thumbOf(l),Qe[l].name,`${a} sprig${a>1?"s":""}`)),...Object.entries(e.dried).filter(([,l])=>l>0).map(([l,a])=>t(v.thumbOf(l),Qe[l].name,`${a} dried`)),...Object.entries(n).map(([l,a])=>t(v.thumbOf(l.replace("+","")),Qe[l.replace("+","")].name,`${a} pinch${a>1?"es":""}${l.endsWith("+")?", dried":""}`))],r=i.bottles.map(l=>t(v.bottleThumb(l),l.label,["","mild","sound","strong"][l.strength])),o=Object.entries(i.seeds).filter(([,l])=>l>0).map(([l,a])=>t(v.thumbOf(l),Qe[l].name,`${a} seed${a>1?"s":""}`));oi(`<h2>What you have</h2><h3>Herbs, in the workshop drawers</h3>${s.length?`<div class="grid">${s.join("")}</div>`:"<p>Nothing picked yet.</p>"}<h3>Bottles, on the stillroom shelf</h3>${r.length?`<div class="grid">${r.join("")}</div>`:"<p>The shelf is bare.</p>"}${o.length?`<h3>Seeds</h3><div class="grid">${o.join("")}</div>`:""}`)};v.openBook=()=>{let i=v.s,e=Object.keys(Qe).filter(o=>i.met[o]||i.stock.raw[o]||i.un["s_"+o]||o==="sage"),t="herbs",n=oi('<div class="row" style="margin:0 0 14px"><button class="btn" data-t="herbs">The herbal</button><button class="btn alt" data-t="notes">My notes</button></div><div class="bk"></div>',{onclose:()=>Gn("book")}),s=n.querySelector(".bk"),r=()=>{if(n.querySelectorAll("[data-t]").forEach(o=>o.className="btn"+(o.dataset.t===t?"":" alt")),t==="herbs")s.innerHTML=e.map(o=>`<div style="display:flex;gap:16px;margin-bottom:16px"><img src="${v.thumbOf(o)}" alt="" style="width:92px;height:92px;object-fit:contain;flex:none"><div><h3 style="margin-top:0">${Et(Qe[o].name)}</h3><p>${Et(C0[o]?.text||"This page is blank.")}</p></div></div>`).join("");else{s.innerHTML='<p>What did you find out? The book will not write itself.</p><textarea aria-label="My notes"></textarea>';let o=s.querySelector("textarea");o.value=i.notes,o.oninput=()=>{i.notes=o.value,v.save()},o.onkeydown=l=>l.stopPropagation()}};n.querySelectorAll("[data-t]").forEach(o=>o.onclick=()=>{t=o.dataset.t,qe("page",.4),r()}),r()};var Po=null,up="";function yr(){Po?.remove(),Po=null,up=""}v.hidePins=yr;var R1=()=>v.near;async function yp(i){if(!i||v.mode!=="walk")return;let e=$h(i.stand),t=v.player;if(v.want=i.id,Math.hypot(t.pos.x-i.at.x,t.pos.z-i.at.z)>Mp&&(!await t.walkTo(Yh(t.pos,e),3.8)||v.want!==i.id||v.mode!=="walk"))return;let n=Ps().find(s=>s.id===i.id);n&&(t.faceTo(n.at.clone().add(q(0,-.42,0))),yr(),n.act())}v.use=yp;var Mp=2.75,ps=q(),Io=q();function C1(){let i=null,e=.27;if(v.player.eyeAt(Zh),Rt.getWorldDirection(ps),!v.locked&&!v.touch&&v.freeAim&&!window.__CENTRE){let s=new rr;s.setFromCamera(v.ptr.n,Rt),ps.copy(s.ray.direction)}let n=(s,r,o=Mp)=>{if(Io.copy(r).sub(Zh),Math.hypot(Io.x,Io.z)>o)return;let a=Io.length(),c=Math.acos(Ct(Io.dot(ps)/a,-1,1))-.28/a;c<e&&(e=c,i=s)};for(let s of Ps())n(s,Io.copy(s.at).add(q(0,-.42,0)).clone());return i}v.act=()=>{if(v.mode!=="walk"||v.busy||Nn())return!1;let i=v.near;return i?.act?(yp(i),!0):i?.pour?(v.pour(),!0):!1};v.pour=()=>{let i=v.near;v.mode==="walk"&&!v.busy&&!Nn()&&i?.pour&&i.pour()};v.tapAt=()=>{if(v.mode!=="walk"||v.busy||Nn())return;let i=v.ptr.p,e=innerHeight/800,t=null,n=80*e;for(let s of Ps()){let r=Si(s.at.clone().add(q(0,-.35,0)));if(r.z>1)continue;let o=Math.hypot(r.x-i.x,(r.y-i.y)*.8);o<n&&(n=o,t=s)}t&&yp(t)};var lp=[],G0=i=>!0;function bp(i){let e=z0.splice(0);for(let a of e)a();let t=v.player;if(!t)return;let n=v.keys;if((v.mode==="walk"||v.mode==="intro")&&!v.busy&&!Nn()){let a=(n.KeyD||n.ArrowRight?1:0)-(n.KeyA||n.ArrowLeft?1:0),c=(n.KeyS||n.ArrowDown?1:0)-(n.KeyW||n.ArrowUp?1:0);if(v.stick&&(a+=v.stick.x,c+=v.stick.y),a||c){t.stop();let h=Math.max(1,Math.hypot(a,c)),u=(n.ShiftLeft||n.ShiftRight?5:3.2)*(v.speed||1),d=a*u/h,f=c*u/h,p=Math.cos(t.yaw),_=Math.sin(t.yaw);a=d*p+f*_,c=-d*_+f*p,a=t.v.x=We(t.v.x,a,12,i),c=t.v.z=We(t.v.z,c,12,i);let m=t.pos.x+a*i,g=t.pos.z+c*i,y=G0(Kh(m))||Kh(m)===v.room;if(!No(m,t.pos.z)&&y&&(t.pos.x=m),No(t.pos.x,g)||(t.pos.z=g),No(t.pos.x,t.pos.z)){let T=$h(t.pos);t.pos.lerp(T,1-Math.exp(-10*i))}v.moved=(v.moved||0)+i}else t.path||t.v.multiplyScalar(Math.exp(-12*i))}else t.path||t.v.set(0,0,0);t.lift=We(t.lift||0,v.room==="shop"&&t.pos.z<.1&&t.pos.x>7&&t.pos.x<12.4?.12:0,8,i),t.update(i),S1(i),v.moth.shy=v.task||_t.vp?q(Rt.position.x+(v.moth.pos.x>Rt.position.x?5:-5),3.2,2.6):null,v.moth.update(i,t.pos);for(let a of v.props.crows||[])a.update(i,t.pos);v.mode!=="title"&&sp();let r=Kh(t.pos.x);r!==v.room&&!v.busy&&v.enterRoom(r),v.task&&v.task.update(i),h1(i);let o=v.mode==="walk"&&!v.busy&&!Nn();if(o){let a=v.near=C1(),c=a?a.id+a.label+!!a.pour:"";if(c!==up){if(yr(),up=c,a){let h=bt("pt",`<div>${v.touch||!a.act?"":"<kbd>E</kbd>"}<span>${Et(a.label)}</span>${a.pour?'<kbd class="f">F</kbd><span class="po">Pour a potion</span>':""}</div>`);h.onclick=u=>{u.stopPropagation(),v.act()},h.querySelector(".po")?.addEventListener("click",u=>{u.stopPropagation(),v.pour()}),Po=Uh(h,a.at)}}else Po&&a&&(Po.at=a.at)}else v.near=null,Po&&yr();Kf(o,!!v.near);let l=rt.time;for(let[a,c,h]of hp)a.rotation.z=Math.sin(l*1.1+c*2)*.025*h,a.rotation.x=Math.sin(l*.8+c)*.02*h;for(let a in v.plots){let c=v.plots[a];if(!c.vis)continue;c.squ=We(c.squ||0,0,5,i);let h=Math.sin(l*1.2+c.i*1.7)*.022+(c===v.active?v.sway*1.3:0),u=v.player.pos.x-c.at.x,d=v.player.pos.z-c.at.z,f=Math.hypot(u,d),p=v.s[c.arr][c.i]?.blight?0:un(Ct((3.4-f)/2.4))*(v.s[c.arr][c.i]?.fierce?.5:.24);if(c.lx=We(c.lx||0,p*u/(f+.01),1.6,i),c.lz=We(c.lz||0,p*d/(f+.01),1.6,i),c.vis.rotation.z=-h-c.lx,c.vis.rotation.x=c.lz,c.vis.scale.set(1-c.squ*.3,1+c.squ,1-c.squ*.3),v.s[c.arr][c.i]?.fierce)for(let _ of c.vis.children)_.userData.jaw!==void 0&&(_.rotation.z=(_.userData.jaw?-.7:.7)+Math.sin(l*5+_.userData.jaw*2+c.i)*.22);for(let _ of c.gl)_.material.opacity2=.3+.22*Math.sin(l*2.2+c.i+_.position.x*3)}for(let a of v.props.forage||[])a.gl.material.opacity2=.32+.24*Math.sin(l*2.4+a.g.position.x);if(v.flare=We(v.flare,0,1.6,i),v.props.fire){for(let[a,c]of v.props.fire.entries())c.scale.y=c.userData.s*(1+.16*Math.sin(l*9+a*2)+v.flare*.9);v.props.fg.material.opacity2=(.34+.05*Math.sin(l*13))*(rt.lampsOff??1)+v.flare*.4;for(let[a,c,h,u]of v.props.flames){let d=rt.lampsOff===void 0||rt.lampsOff>.9?1:0;a.visible=c.visible=!!d,c.scale.setScalar(u*(1+.06*Math.sin(l*17+u*9)))}v.room==="workshop"&&Math.random()<i*5&&Tt(q(.5+Se(-.4,.4),.5,.3),{n:1,color:"#ff9a3a",speed:.3,up:1.4,size:.035,life:1.3,soft:2,wob:.5,k:1.6}),v.room==="workshop"&&Math.random()<i*2&&!v.task&&Tt(q(.5+Se(-.4,.4),1.5,.05),{n:1,color:"#e8fff6",speed:.05,up:.5,size:.17,life:2.6,alpha:.1,grow:1.8,wob:.25})}if((v.room==="workshop"||v.room==="shop")&&Math.random()<i*1.2){let a=v.room==="shop"?11.4:0;Tt(q(a+Se(-5,5),Se(.8,3.6),Se(-1.2,2)),{n:1,color:"#8a7f6a",speed:.08,size:.02,life:5,wob:.1,alpha:.6})}if((v.room==="garden"||v.room==="lane")&&Math.random()<i*2.2){let a=Ja()==="dusk"||Ja()==="night";Tt(q(t.pos.x+Se(-6,6),a?Se(.3,2):Se(2,4.6),Se(-2,3)),{n:1,color:a?"#d8f06a":["#b8b09a","#8f8874"],speed:.2,up:a?.05:0,grav:a?0:.12,size:a?.08:.05,life:5,soft:a?2:1,wob:.5,drag:.4})}{let a=v.props.held,c=v.lant&&(v.mode==="walk"||v.mode==="cut")&&!_t.vp;a.visible=!!c;let h=c?1:0;v.lk=We(v.lk||0,h,7,i),Rt.getWorldDirection(ps);let u=Math.sin(t.step)*.012*t.bob;if(c){let d=q(-ps.z,0,ps.x).normalize();a.position.copy(Rt.position).addScaledVector(ps,.62).addScaledVector(d,.3+u).add(q(0,-.36+Math.abs(Math.cos(t.step))*.014*t.bob-(1-v.lk)*.3,0)),a.rotation.y=t.yaw,v.props.lantern.rotation.z=-u*5+Math.sin(l*1.7)*.03,v.props.lg.position.y=.08}pt.uL3.value.set(Rt.position.x+ps.x*.7,1.45,Rt.position.z+ps.z*.7,v.lk*.95+(v.warm||0)*1.5)}for(let a of[...lp])a.t+=i*2.4,a.m.scale.setScalar(1+a.t*.6),a.m.material.opacity2=.8*(1-a.t),a.t>=1&&(mt.remove(a.m),lp.splice(lp.indexOf(a),1));rp(i),v.ptr.just=!1,v.ptr.prev.x=v.ptr.p.x,v.ptr.prev.y=v.ptr.p.y}var Uo=document.getElementById("c"),X0="simples3d.cfg",Ds={quality:null,sound:!0};try{Object.assign(Ds,JSON.parse(localStorage.getItem(X0))||{})}catch{}var V0=()=>{try{localStorage.setItem(X0,JSON.stringify(Ds))}catch{}},I1=new URLSearchParams(location.search).get("q");rt.quality=I1||Ds.quality||"high";hs.on=Ds.sound;window.G=v;window.EN=Df;window.UI=Ao;window.STORY=qh;window.TASKS=Jf;window.CORE=Sp;async function P1(){Rf(Uo),wf(),Pf();let i=[...Object.keys(Qe).filter(c=>c!=="willow").map(c=>"plant_"+c),...Object.keys(Qe).map(c=>"sprig_"+c),...Object.keys(Qe).filter(c=>!["willow","cap"].includes(c)).map(c=>"bundle_"+c),"sprig_lace2","sprout","pot","cauldron","mortar","pestle","ladle","bellows","book","can","sachet","crow","moth","lantern","skull","scissors","basket","bee",...Object.keys(fr).map(c=>"stopper_"+c)],e=0,t=i.length+20,n=document.querySelector(".lb i"),s=c=>{e+=c,n.style.width=e/t*100+"%"},r=[],o=[...i];await Promise.all([...rl.map(c=>Mf(c).then(()=>s(4)).catch(h=>r.push(c+" "+h))),...Array.from({length:8},async()=>{for(;o.length;){let c=o.shift();await bf(c).catch(h=>r.push(c)),s(1)}}),document.fonts.load("700 40px Caveat"),document.fonts.load("400 20px Fraunces"),document.fonts.load("700 20px Fraunces")]),r.length&&console.warn("missing",r.join(", ")),v.fails=r,pp(),v.player=new kh,v.player.onstep=()=>qe("clunk",.09,1.7),v.moth=new zh,mp(),Xf(Mo("moth",It("moth"),{up:5})),rl.forEach((c,h)=>{let u=bt("rb",mr[c]+`<span>${I0[c]}</span><kbd>${h+1}</kbd><i class="dot"></i>`,"button",Xi);u.dataset.r=c,u.onclick=()=>{u.blur(),v.mode==="walk"&&v.room!==c&&v.go(c)}}),wo("bag","What you have (I)",()=>v.mode==="walk"&&v.openBag()),wo("book","Herbal and notes (B)",()=>v.mode==="walk"&&v.openBook()),wo("lamp","Lantern (L)",()=>q0()),wo("cog","Settings (Esc)",fl),rt.time=0;let l=performance.now(),a=c=>{let h=Math.min(.05,(c-l)/1e3)*(window.__SPEED||1);l=c,wp(h),window.__MANUAL||requestAnimationFrame(a)};N1(),window.__MANUAL?(window.__step=(c=1/30,h=1,u=!0)=>{for(let d=0;d<h;d++)wp(c,u&&d===h-1)},wp(1/30)):requestAnimationFrame(a),document.getElementById("load").classList.add("gone"),setTimeout(()=>document.getElementById("load").remove(),1200),window.__ready=!0}var q0=()=>{v.mode==="walk"&&(v.lant=!v.lant,qe(v.lant?"pop":"hiss",.35,v.lant?.7:1.3))},Qh=0,eu=0;function wp(i,e=!0){if(rt.dt=i,rt.time+=i,Y0(),bp(i),Af(i,v.room),Lf(i),Gf(),rt.quality==="low")for(let t in Mt)Mt[t].root.visible=Math.abs(Mt[t].x-Rt.position.x)<20;L1(),e&&Cf(),!window.__TEST&&!Ds.quality&&(eu++,eu>60&&(Qh=Qh*.97+i*.03,eu>240&&Qh>.024&&(rt.quality=rt.quality==="high"?"medium":"low",vo(),eu=0,Qh=0)))}var Zt={x:innerWidth/2,y:innerHeight/2,down:!1,just:!1};window.__raw=Zt;function Y0(){let i=v.ptr;i.p.x=Zt.x,i.p.y=Zt.y,i.n.set(Zt.x/innerWidth*2-1,-(Zt.y/innerHeight)*2+1),i.down=Zt.down,Zt.just&&(i.just=!0,Zt.just=!1,i.prev.x=Zt.x,i.prev.y=Zt.y)}var tu=!1,Mr=!1,Zn=null,K0=0;v.freeAim=!0;var $0=()=>v.mode==="walk"&&!Nn()&&!v.busy,Ep=()=>{if(!(Mr||v.touch||window.__TEST||v.locked)){K0=performance.now();try{Uo.requestPointerLock({unadjustedMovement:!1})?.catch?.(()=>{tu||(Mr=!0)})}catch{Mr=!0}}};document.addEventListener("pointerlockchange",()=>{let i=v.locked;v.locked=document.pointerLockElement===Uo,v.locked?tu=!0:i&&$0()&&!Tp&&fl(),Tp=!1});document.addEventListener("pointerlockerror",()=>{tu||(Mr=!0)});var Tp=!1;function L1(){let i=$0();!i&&v.locked?(Tp=!0,document.exitPointerLock(),Zt.x=innerWidth/2,Zt.y=innerHeight/2):i&&!v.locked&&tu&&!Mr&&document.hasFocus()&&performance.now()-K0>1400&&Ep(),document.body.classList.toggle("free",!v.locked),sl.style.display=i&&!v.locked&&!v.touch&&!window.__TEST?"":"none",sl.textContent=Mr?"Hold and drag to look around":"Click to look around",il.style.display=v.touch&&v.mode==="walk"?"":"none"}var W0=(i,e,t)=>{let n=v.player;n.turn=0;let s=t*Rt.fov/64;n.yaw-=i*s,n.pitch=Ct(n.pitch-e*s,-1.25,1.15)};Uo.addEventListener("pointerdown",i=>{if(Lh(),v.touch=i.pointerType==="touch",Zt.x=i.clientX,Zt.y=i.clientY,Zt.down=!0,Zt.just=!0,Y0(),v.mode==="walk")if(v.locked)v.act();else{Zn={x:i.clientX,y:i.clientY,d:0,id:i.pointerId},v.touch||Ep();try{Uo.setPointerCapture(i.pointerId)}catch{}}else try{Uo.setPointerCapture(i.pointerId)}catch{}});addEventListener("pointermove",i=>{if(v.locked){v.mode==="walk"&&W0(i.movementX,i.movementY,.0022);return}if(Zt.x=i.clientX,Zt.y=i.clientY,Zn&&Zn.id===i.pointerId&&v.mode==="walk"){let e=i.clientX-Zn.x,t=i.clientY-Zn.y;Zn.d+=Math.abs(e)+Math.abs(t),Zn.x=i.clientX,Zn.y=i.clientY,W0(-e,-t,v.touch?.0052:.0034)}});addEventListener("pointerup",i=>{Zt.down=!1,Zn&&Zn.id===i.pointerId&&(Zn.d<9&&!v.locked&&(v.touch?v.tapAt():(Mr||window.__TEST)&&v.act()),Zn=null)});addEventListener("pointercancel",()=>{Zt.down=!1,Zn=null});addEventListener("blur",()=>{Zt.down=!1,v.keys={}});{let i=il,e=i.firstElementChild,t=null,n=s=>{let r=i.getBoundingClientRect(),o=(s.clientX-r.left-r.width/2)/(r.width/2),l=(s.clientY-r.top-r.height/2)/(r.height/2),a=Math.max(1,Math.hypot(o,l));v.stick={x:o/a,y:l/a},e.style.transform=`translate(${o/a*34}px,${l/a*34}px)`};i.onpointerdown=s=>{t=s.pointerId,i.setPointerCapture(t),n(s)},i.onpointermove=s=>{s.pointerId===t&&n(s)},i.onpointerup=i.onpointercancel=()=>{t=null,v.stick=null,e.style.transform=""}}addEventListener("wheel",i=>{v.mode==="walk"&&!Nn()&&(v.zoom=Ct(v.zoom+Math.sign(i.deltaY)*.08,.4,1.1))},{passive:!0});addEventListener("contextmenu",i=>i.preventDefault());addEventListener("keydown",i=>{if(Lh(),/INPUT|TEXTAREA/.test(document.activeElement?.tagName))return;let e=i.code;if(["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Space","Tab"].includes(e)&&i.preventDefault(),i.repeat)return;if(v.keys[e]=!0,e==="Escape"&&!v.locked){Nn()?document.querySelector(".sheet .x")?.click():fl();return}if(Nn()){if(e==="KeyE"||e==="Enter"||e==="Space"){let n=document.querySelectorAll(".sheet .btn");n.length===1&&n[0].click()}return}if(v.mode!=="walk")return;(e==="KeyE"||e==="Enter")&&v.act(),e==="Space"&&v.player.jump(4.2),(e==="KeyI"||e==="Tab")&&v.openBag(),e==="KeyB"&&v.openBook(),e==="KeyF"&&v.pour(),e==="KeyL"&&q0();let t=["Digit1","Digit2","Digit3","Digit4","Digit5"].indexOf(e);if(t>=0){let n=Xi.children[t];n&&!n.classList.contains("lock")&&n.click()}});addEventListener("keyup",i=>v.keys[i.code]=!1);function N1(){let i=v.hasSave();cs("dusk",!0),v.enterRoom("lane"),v.view(q(26.6,1.5,3),q(17.2,2.75,.2),54),v.snap=!0,v.moth.pos.set(24.2,1.8,1.2),v.moth.go(null,q(24,1.75,1.35));let e=bt("title",'<h1>Simples</h1><p>what grows, what boils, what wakes</p><div class="row"></div>'),t=e.querySelector(".row"),n=async r=>{Lh(),Ep(),qe("creak",.5,.8),e.remove(),await _r(1,.8),v.unview(),await r()},s=(r,o,l)=>{let a=bt("btn "+o,r,"button",t);a.onclick=()=>n(l)};i&&s(`Go on, day ${i.day}`,"",Z0),s(i?"Begin again":"Begin",i?"alt":"",D1)}async function D1(){v.reset(),await op(),cs("dusk",!0),v.player.pos.set(28.6,0,1.75),v.player.yaw=Math.PI/2-.05,v.player.pitch=.05,v.room="",v.enterRoom("lane"),v.moth.pos.set(26.4,1.7,1.4),v.snap=!0,v.hudHour(),Ns(),await _r(0,1.8),v.mode="walk",wi(!0),fs()}async function Z0(){v.load();let i=v.s;Dn(),v.player.pos.set(-2.2,0,1.9),v.player.yaw=-.42,v.player.pitch=-.04,v.room="",v.enterRoom("workshop"),v.moth.pos.set(-1,1.8,.8),v.snap=!0,cs(vr(),!0),v.hudHour(),Ns(),await _r(0,1),i.card&&await hl(),v.mode="walk",wi(!0),fs()}v.resume=Z0;function fl(){if(v.mode==="title"||v.mode==="cut")return;let i=oi('<h2>Settings</h2><h3>Picture</h3><div class="row q" style="margin-top:4px"></div><h3>Sound</h3><div class="row" style="margin-top:4px"><button class="btn alt snd"></button><button class="btn alt fs">Full screen</button></div><h3>Keys</h3><p>Look: the mouse. Walk: W A S D. Faster: shift. Do things: E or click. Pour a potion on a plant: F. Lantern: L. Hop: space. Straight to a room: 1 to 5. What you have: I. Herbal and notes: B. Look closer: mouse wheel.</p>'),e=i.querySelector(".q");for(let[n,s]of[["high","Fine"],["medium","Middling"],["low","Light and quick"]]){let r=bt("btn"+(rt.quality===n?"":" alt"),s,"button",e);r.onclick=()=>{rt.quality=Ds.quality=n,V0(),vo(),fl()}}let t=i.querySelector(".snd");t.textContent=hs.on?"Sound is on":"Sound is off",t.onclick=()=>{Ds.sound=!hs.on,w0(Ds.sound),V0(),fl()},i.querySelector(".fs").onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen?.()}P1().catch(i=>{console.error(i),document.querySelector(".ls").textContent="Something went wrong: "+i.message});})();
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
