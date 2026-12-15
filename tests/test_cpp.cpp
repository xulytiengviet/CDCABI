#include "cdcabi.hpp"
int main(){return cdc::dot({8,2,5,1,3,7},{1,-1,0,1,-1,1})==11 && cdc::pack({1,0,-1,1,0})[0]==196 && cdc::pack({}).empty()?0:1;}
