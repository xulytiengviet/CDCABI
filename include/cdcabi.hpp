#ifndef CDCABI_HPP
#define CDCABI_HPP
#include "cdcabi.h"
#include <vector>
#include <stdexcept>
namespace cdc {
inline std::vector<uint8_t> pack(const std::vector<int8_t>& t){
  std::vector<uint8_t> r(cdc_t5_size(t.size())); int8_t dummy=0; uint8_t b=0;
  if(cdc_t5_pack(t.empty()?&dummy:t.data(),t.size(),r.empty()?&b:r.data(),r.size())) throw std::invalid_argument("CDC trit");
  return r;
}
inline int32_t dot(const std::vector<int8_t>& x,const std::vector<int8_t>& w){
  if(x.size()!=w.size()) throw std::invalid_argument("CDC shape");
  int32_t result=0; int8_t z=0;
  if(cdc_trit_dot_i8(x.empty()?&z:x.data(),w.empty()?&z:w.data(),x.size(),&result)) throw std::invalid_argument("CDC dot");
  return result;
}
}
#endif
