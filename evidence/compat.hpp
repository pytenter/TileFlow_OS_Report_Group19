// For the isolated macOS probe only. Fail if an offline image copy is ever attempted.
#ifdef __APPLE__
#include <cstdlib>
#ifndef RENAME_NOREPLACE
#define RENAME_NOREPLACE 1
#endif
inline int renameat2(int,const char*,int,const char*,unsigned){ std::abort(); }
#endif
