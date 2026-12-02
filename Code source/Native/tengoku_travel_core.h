#ifndef LID_TENGOKU_TRAVEL_CORE_R361_H
#define LID_TENGOKU_TRAVEL_CORE_R361_H
#include <stdint.h>
/* Pure checkpoint policy: next-floor arrival or native checkpoint return. */
#define LID_TRAVEL_MASK ((UINT64_C(1)<<40)-1)
static int lid_travel_goal(unsigned goal){return goal==10||goal==20||goal==30||goal==40||goal==51||(goal>=101&&goal<=451&&(goal-51)%50==0);}
static uint64_t lid_travel_bit(unsigned completed){return completed>=60&&completed<=450&&completed%10==0?UINT64_C(1)<<((completed-60)/10):0;}
static uint64_t lid_travel_arrival_bit(unsigned goal,unsigned arrived){
    return lid_travel_goal(goal)&&arrived<=goal&&arrived>=61&&arrived<=451&&(arrived-61)%10==0?lid_travel_bit(arrived-1):0;
}
static uint64_t lid_travel_return_bit(unsigned goal,unsigned completed,int native_machine){
    return native_machine&&lid_travel_goal(goal)&&completed<goal?lid_travel_bit(completed):0;
}
static int lid_travel_allowed(unsigned goal,uint64_t unlocked,unsigned destination){
    if(!lid_travel_goal(goal)||goal<51||(unlocked&~LID_TRAVEL_MASK))return 0;
    if(destination==52)return 1;
    return destination<=goal&&destination>=61&&destination<=451&&(destination-61)%10==0&&
        (unlocked&lid_travel_bit(destination-1))!=0;
}
static unsigned lid_travel_choices(unsigned goal,uint64_t unlocked,unsigned out[41]){
    unsigned n=0;if(!out||!lid_travel_allowed(goal,unlocked,52))return 0;out[n++]=52;
    for(unsigned f=61;f<=451;f+=10)if(lid_travel_allowed(goal,unlocked,f))out[n++]=f;return n;
}
static unsigned lid_travel_floor(const uint16_t*text,unsigned units){
    static const char prefix[]="HVN_FLR_";unsigned n=0;
    if(!text||units!=13||text[12])return 0;
    for(unsigned i=0;i<8;i++)if(text[i]!=(uint16_t)prefix[i])return 0;
    for(unsigned i=8;i<12;i++){if(text[i]<'0'||text[i]>'9')return 0;n=n*10+text[i]-'0';}
    return n>=1&&n<=401?n+50:0;
}
static int lid_travel_floor_id(unsigned floor,uint16_t out[13]){
    static const char prefix[]="HVN_FLR_";if(!out||floor<51||floor>451)return 0;
    for(unsigned i=0;i<8;i++)out[i]=(uint16_t)prefix[i];unsigned n=floor-50;
    for(unsigned i=12;i>8;){--i;out[i]=(uint16_t)('0'+n%10);n/=10;}out[12]=0;return 1;
}
static uint32_t lid_travel_hash(const unsigned char*p,unsigned n){uint32_t h=2166136261u;for(unsigned i=0;i<n;i++)h=(h^p[i])*16777619u;return h;}
static uint32_t lid_travel_r32(const unsigned char*p){return (uint32_t)p[0]|(uint32_t)p[1]<<8|(uint32_t)p[2]<<16|(uint32_t)p[3]<<24;}
static uint64_t lid_travel_r64(const unsigned char*p){return lid_travel_r32(p)|(uint64_t)lid_travel_r32(p+4)<<32;}
static void lid_travel_w32(unsigned char*p,uint32_t x){for(unsigned i=0;i<4;i++)p[i]=(unsigned char)(x>>(i*8));}
static void lid_travel_w64(unsigned char*p,uint64_t x){lid_travel_w32(p,(uint32_t)x);lid_travel_w32(p+4,(uint32_t)(x>>32));}
static int lid_travel_equal(const void*a,const void*b,unsigned n){const unsigned char*x=a,*y=b;for(unsigned i=0;i<n;i++)if(x[i]!=y[i])return 0;return 1;}
static int lid_travel_zero(const unsigned char*p,unsigned n){for(unsigned i=0;i<n;i++)if(p[i])return 0;return 1;}
static void lid_travel_copy(unsigned char*out,const unsigned char*in,unsigned n){for(unsigned i=0;i<n;i++)out[i]=in[i];}
/* Persistent record is run/config-bound, not process/nonce-bound. */
static int lid_travel_state_decode(uint64_t*out,const unsigned char*p,unsigned n,const unsigned char*run,const unsigned char*config){
    if(!out||!p||!run||!config||n!=128||!lid_travel_equal(p,"LIDTRS01",8)||lid_travel_r32(p+8)!=1||lid_travel_r32(p+12)!=128||
       !lid_travel_equal(p+16,run,32)||!lid_travel_equal(p+48,config,32)||!lid_travel_zero(p+88,36)||
       lid_travel_r32(p+124)!=lid_travel_hash(p,124)||(lid_travel_r64(p+80)&~LID_TRAVEL_MASK))return 0;
    *out=lid_travel_r64(p+80);return 1;
}
static void lid_travel_state_encode(unsigned char out[128],uint64_t mask,const unsigned char*run,const unsigned char*config){
    for(unsigned i=0;i<128;i++)out[i]=0;lid_travel_copy(out,(const unsigned char*)"LIDTRS01",8);
    lid_travel_w32(out+8,1);lid_travel_w32(out+12,128);lid_travel_copy(out+16,run,32);lid_travel_copy(out+48,config,32);
    lid_travel_w64(out+80,mask&LID_TRAVEL_MASK);lid_travel_w32(out+124,lid_travel_hash(out,124));
}
#endif
