
#pragma once

#include <string>

namespace vectordb {

void init_logging(const std::string& log_level, const std::string& log_output,
                  const std::string& log_format);

}  // namespace vectordb
