cmake_minimum_required(VERSION 3.23)
set(CMAKE_CXX_STANDARD 17)

set(NODE1 "Node1")
set(NODE2 "Node2")
set(NODE3 "Node3")
project(${NODE1} VERSION 0.0.1)
project(${NODE2} VERSION 0.0.1)
project(${NODE3} VERSION 0.0.1)

# Find Boost library
# Note: We only use boost/crc.hpp which is header-only, so we don't need any compiled components
find_package(Boost QUIET)
if(Boost_FOUND)
    message(STATUS "Boost found: ${Boost_VERSION}")
    message(STATUS "Boost include dirs: ${Boost_INCLUDE_DIRS}")
else()
    message(STATUS "Boost not found via find_package, trying alternative methods...")
    # For header-only components like boost/crc.hpp, we can set the include directory manually
    # Users can set BOOST_ROOT environment variable or BOOST_INCLUDE_DIR
    if(DEFINED ENV{BOOST_ROOT})
        set(Boost_INCLUDE_DIRS "$ENV{BOOST_ROOT}")
        message(STATUS "Using BOOST_ROOT: ${Boost_INCLUDE_DIRS}")
    elseif(DEFINED ENV{BOOST_INCLUDE_DIR})
        set(Boost_INCLUDE_DIRS "$ENV{BOOST_INCLUDE_DIR}")
        message(STATUS "Using BOOST_INCLUDE_DIR: ${Boost_INCLUDE_DIRS}")
    else()
        # Try common Windows locations
        if(EXISTS "C:/local/boost")
            set(Boost_INCLUDE_DIRS "C:/local/boost")
            message(STATUS "Found Boost at: ${Boost_INCLUDE_DIRS}")
        elseif(EXISTS "C:/boost")
            set(Boost_INCLUDE_DIRS "C:/boost")
            message(STATUS "Found Boost at: ${Boost_INCLUDE_DIRS}")
        else()
            message(WARNING "Boost not found in standard locations.")
            message(WARNING "Please set BOOST_ROOT environment variable or install Boost.")
            message(WARNING "Since we only use header-only boost/crc.hpp, you can download Boost and extract it.")
            # Try to find boost/crc.hpp in common locations
            file(GLOB_RECURSE BOOST_CRC_HPP 
                "C:/boost*/boost/crc.hpp"
                "C:/local/boost*/boost/crc.hpp"
                "D:/boost*/boost/crc.hpp"
                "D:/local/boost*/boost/crc.hpp"
            )
            if(BOOST_CRC_HPP)
                get_filename_component(Boost_INCLUDE_DIRS "${BOOST_CRC_HPP}" DIRECTORY)
                get_filename_component(Boost_INCLUDE_DIRS "${Boost_INCLUDE_DIRS}" DIRECTORY)
                message(STATUS "Found boost/crc.hpp, using: ${Boost_INCLUDE_DIRS}")
            else()
                message(FATAL_ERROR "Could not find boost/crc.hpp. Please install Boost or set BOOST_ROOT.")
            endif()
        endif()
    endif()
    # Verify that boost/crc.hpp exists
    if(NOT EXISTS "${Boost_INCLUDE_DIRS}/boost/crc.hpp")
        message(FATAL_ERROR "boost/crc.hpp not found at ${Boost_INCLUDE_DIRS}/boost/crc.hpp")
    endif()
endif()

add_subdirectory(JUCE)
file(GLOB INCLUDE_FILE include/*.h include/*.cpp)

macro(setup name)
    juce_add_gui_app(${name} PRODUCT_NAME ${name})
    juce_generate_juce_header(${name})
    target_link_libraries(${name}
            PRIVATE
            juce::juce_analytics
            juce::juce_audio_basics
            juce::juce_audio_devices
            juce::juce_audio_formats
            juce::juce_audio_plugin_client
            juce::juce_audio_processors
            juce::juce_audio_utils
            juce::juce_box2d
            juce::juce_core
            juce::juce_cryptography
            juce::juce_data_structures
            juce::juce_dsp
            juce::juce_events
            juce::juce_graphics
            juce::juce_gui_basics
            juce::juce_gui_extra
            juce::juce_opengl
            juce::juce_osc
            juce::juce_product_unlocking
            juce::juce_video
            PUBLIC
            juce::juce_recommended_config_flags
            juce::juce_recommended_warning_flags)
    # Add Boost include directories
    if(Boost_INCLUDE_DIRS)
        target_include_directories(${name} PRIVATE ${Boost_INCLUDE_DIRS})
    endif()
    target_sources(${name}
            PRIVATE
            ${INCLUDE_FILE}
            )
endmacro(setup)

setup(${NODE1})
setup(${NODE2})
setup(${NODE3})
target_include_directories(${NODE1} PRIVATE Node1)
target_include_directories(${NODE2} PRIVATE Node2)
target_include_directories(${NODE3} PRIVATE Node3)
