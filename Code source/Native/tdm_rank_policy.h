#ifndef LID_TDM_RANK_POLICY_H
#define LID_TDM_RANK_POLICY_H
/* EXE762E master_tdm_rank. Values only; no native/game/process calls. */
static const int lid_tdm_min[15]={0,200,400,800,1200,1600,2200,2800,3400,4200,5000,5800,6800,7800,8800};
static int lid_tdm_rank_index(int point){
    if(point<0||point>=10000)return -1;
    int rank=0;while(rank<14&&point>=lid_tdm_min[rank+1])rank++;return rank;
}
static int lid_tdm_row_scale(int index,long long minimum,long long maximum){
    if(index<0||index>=15)return 0;
    int next=index==14?10000:lid_tdm_min[index+1];
    if(minimum==lid_tdm_min[index]&&maximum==next)return 1;
    return minimum==lid_tdm_min[index]/2&&maximum==(index==14?10000:next/2)?2:0;
}
#endif
