cmake_minimum_required(VERSION 3.16)
project(frpc_cpp_runtime LANGUAGES CXX)

find_program(frpc_ccache NAMES ccache)
if(frpc_ccache)
  get_filename_component(frpc_cxx_real "${CMAKE_CXX_COMPILER}" REALPATH)
  if(NOT frpc_cxx_real STREQUAL frpc_ccache)
    set(CMAKE_CXX_COMPILER_LAUNCHER "${frpc_ccache}")
  endif()
endif()

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

add_executable(
  frpc_loopback
  loopback.cpp
  client_outbound_api.cpp
  client_inbound_api.cpp
  client_connector.cpp
  server_outbound_api.cpp
  server_inbound_api.cpp
  server_connector.cpp
)

target_include_directories(frpc_loopback PRIVATE ${CMAKE_CURRENT_SOURCE_DIR})

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
  target_compile_options(frpc_loopback PRIVATE -Wall -Wextra -Werror)
endif()
