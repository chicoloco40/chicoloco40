cmake_minimum_required(VERSION 3.15)
project(CL40_AI_Engine VERSION 1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Enable clean warnings for MSVC Code Analysis
if(MSVC)
    add_compile_options(/W4)
else()
    add_compile_options(-Wall -Wextra)
endif()

add_executable(CL40_AI_Engine main.cpp)
