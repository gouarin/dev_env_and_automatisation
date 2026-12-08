find_package(GTest)

set(COMMON_BASE
    main.cpp
)

set(SPLINART_TESTS
    test_circle.cpp
    test_spline.cpp
    test_image.cpp
)

foreach(filename IN LISTS SPLINART_TESTS)
    string(REPLACE ".cpp" "" targetname ${filename})
    add_executable(${targetname} ${COMMON_BASE} ${filename})
    target_link_libraries(${targetname} PRIVATE splinart GTest::gtest_main GTest::gtest)
    target_compile_definitions(${targetname} PRIVATE SPLINART_TEST_DATA_DIR="${CMAKE_CURRENT_SOURCE_DIR}/data")
endforeach()

add_executable(test_splinart ${COMMON_BASE} ${SPLINART_TESTS})
target_link_libraries(test_splinart PRIVATE splinart GTest::gtest_main GTest::gtest)
target_compile_definitions(test_splinart PRIVATE SPLINART_TEST_DATA_DIR="${CMAKE_CURRENT_SOURCE_DIR}/data")
