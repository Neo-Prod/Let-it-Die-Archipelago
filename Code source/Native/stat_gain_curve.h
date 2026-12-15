#ifndef LID_STAT_GAIN_CURVE_R352_H
#define LID_STAT_GAIN_CURVE_R352_H
#include <stddef.h>
/* Pure bounded data/math only. No hook, game pointer or ownership inference. */
typedef struct LidStatGains {int schema;int gain[6][9];} LidStatGains;
static int lid_sg_valid(const LidStatGains*c){
 if(!c||(c->schema!=0&&c->schema!=1))return 0;
 if(!c->schema)return 1;
 for(unsigned i=0;i<6;i++)for(unsigned j=0;j<9;j++)
  if(c->gain[i][j]<0||c->gain[i][j]>(i?10000:100000))return 0;
 return 1;
}
static int lid_sg_total(const LidStatGains*c,unsigned stat,unsigned count,long long*out){
 long long n=0;if(!c||c->schema!=1||stat>=6||count>44||!out)return 0;
 for(unsigned receipt=1;receipt<=count;receipt++)n+=c->gain[stat][receipt/5];
 *out=n;return 1;
}
static int lid_sg_ws(char c){return c==' '||c=='\t'||c=='\r'||c=='\n';}
/* Optional flat field in Client's existing JSON result. Missing = legacy.
   Exact54 unsigned integers; malformed/duplicate fields never enable a curve. */
static int lid_sg_parse_json(const char*s,size_t length,LidStatGains*out){
 static const char key[]="\"stat_gains_v1\"";LidStatGains value={0};size_t found=length;int seen=0;
 if(!s||!out)return 0;
 for(size_t p=0;p+sizeof(key)-1<=length;p++){
  unsigned i=0;while(i<sizeof(key)-1&&s[p+i]==key[i])i++;
  if(i==sizeof(key)-1){
   size_t before=p;while(before&&lid_sg_ws(s[before-1]))before--;
   if(before&&s[before-1]!='{'&&s[before-1]!=',')continue;
   if(seen)return 0;seen=1;found=p+sizeof(key)-1;
  }
 }
 if(!seen){*out=value;return 1;}
 size_t p=found;while(p<length&&lid_sg_ws(s[p]))p++;
 if(p>=length||s[p++]!=':')return 0;
 while(p<length&&lid_sg_ws(s[p]))p++;
 if(p>=length||s[p++]!='"')return 0;
 for(unsigned index=0;index<54;index++){
  unsigned number=0,digits=0,maximum=index<9?100000:10000;
  while(p<length&&s[p]>='0'&&s[p]<='9'){
   if(++digits>6)return 0;number=number*10+(unsigned)(s[p++]-'0');if(number>maximum)return 0;
  }
  if(!digits||p>=length)return 0;value.gain[index/9][index%9]=(int)number;
  if(s[p++]!=(index==53?'"':','))return 0;
 }
 while(p<length&&lid_sg_ws(s[p]))p++;
 if(p>=length||(s[p]!=','&&s[p]!='}'))return 0;
 value.schema=1;if(!lid_sg_valid(&value))return 0;*out=value;return 1;
}
#endif
