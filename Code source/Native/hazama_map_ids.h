#ifndef LID_HAZAMA_MAP_IDS_R351_H
#define LID_HAZAMA_MAP_IDS_R351_H
/* Generated read-only master_area_connect_node 4HMA and master_floor IDs.
   No new game address, pointer, hook or native call. LAS and later HVN excluded. */
#include "tengoku_map_ids.h"
typedef struct R351Map {const char*floor;const char*area;unsigned physical;} R351Map;
static const R351Map r351_maps[]={
{"HZM_FLR_01","HZM_AREA_000",41},
{"HZM_FLR_02","HZM_AREA_020",42},
{"HZM_FLR_03","HZM_AREA_030",43},
{"HZM_FLR_03","HZM_AREA_031",43},
{"HZM_FLR_04","HZM_AREA_040",44},
{"HZM_FLR_04","HZM_AREA_041",44},
{"HZM_FLR_04","HZM_AREA_042",44},
{"HZM_FLR_05","HZM_AREA_001",45},
{"HZM_FLR_05","HZM_AREA_004",45},
{"HZM_FLR_05","HZM_AREA_050",45},
{"HZM_FLR_05","HZM_AREA_051",45},
{"HZM_FLR_05","HZM_AREA_052",45},
{"HZM_FLR_06","HZM_AREA_001",46},
{"HZM_FLR_06","HZM_AREA_060",46},
{"HZM_FLR_06","HZM_AREA_061",46},
{"HZM_FLR_06","HZM_AREA_062",46},
{"HZM_FLR_06","HZM_AREA_063",46},
{"HZM_FLR_06","HZM_AREA_064",46},
{"HZM_FLR_07","HZM_AREA_001",47},
{"HZM_FLR_07","HZM_AREA_070",47},
{"HZM_FLR_07","HZM_AREA_071",47},
{"HZM_FLR_07","HZM_AREA_072",47},
{"HZM_FLR_07","HZM_AREA_073",47},
{"HZM_FLR_08","HZM_AREA_001",48},
{"HZM_FLR_08","HZM_AREA_004",48},
{"HZM_FLR_08","HZM_AREA_080",48},
{"HZM_FLR_08","HZM_AREA_081",48},
{"HZM_FLR_08","HZM_AREA_082",48},
{"HZM_FLR_09","HZM_AREA_001",49},
{"HZM_FLR_09","HZM_AREA_004",49},
{"HZM_FLR_09","HZM_AREA_090",49},
{"HZM_FLR_10","HZM_AREA_001",50},
{"HVN_FLR_0001","HVN_AREA_000",51},
};
static int r351_map_text(const char*a,const char*b,unsigned cap){
 for(unsigned i=0;i<cap;i++){if(a[i]!=b[i])return 0;if(!a[i])return 1;}return 0;
}
static unsigned r351_map_floor(const char*floor,const char*area){
 unsigned high=r358_map_floor(floor,area);if(high)return high;
 for(unsigned i=0;i<sizeof(r351_maps)/sizeof(r351_maps[0]);i++)
  if(r351_map_text(floor,r351_maps[i].floor,16)&&r351_map_text(area,r351_maps[i].area,32))return r351_maps[i].physical;
 return 0;
}
#endif
