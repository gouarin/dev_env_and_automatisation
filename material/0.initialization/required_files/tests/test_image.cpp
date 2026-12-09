// SPDX-License-Identifier: BSD-3-Clause
// Copyright 2023 SPLINART TEAM. All rights reserved.

#include <gtest/gtest.h>
#include <opencv2/opencv.hpp>
#include <splinart/build_img.hpp>
#include <splinart/imshow.hpp>
#include <splinart/shapes.hpp>
#include <xtensor/generators/xrandom.hpp>

// The reference image was created with
//
//   splinart-cpp --seed 42 --img-size 200 --nb-samples 1000 --output
//   tests/data/reference.png
//
// Run this command again if a change of splinart-cpp is meant to change the
// image.
                 TEST   (   image   ,
             same_as_reference     )    {
          xt::random::seed  (  42  )  ; auto
        circles = splinart::random_circles ( 1
       )  ;  auto img = splinart::build_img ( {
     200  ,  200  }  ,  circles  , 1000 ) ; const
    cv::Mat  result  =  splinart::to_mat ( img ) ;
   const   cv::Mat   reference   =   cv::imread   (
  SPLINART_TEST_DATA_DIR      "/reference.png"     ,
  cv::IMREAD_UNCHANGED              )              ;

 ASSERT_FALSE   (   reference   .  empty  (  )  )  <<
 "cannot read "       <<       SPLINART_TEST_DATA_DIR
 "/reference.png"  ;  ASSERT_EQ ( result . size ( ) ,
 reference . size ( ) ) ; ASSERT_EQ ( result . type (
  )    ,    reference    .    type    (    )   )   ;

   cv::Mat  diff ; cv::absdiff ( result , reference
    ,   diff   )   ;   const  int  nb_different  =
     cv::countNonZero  ( diff . reshape ( 1 ) ) ;
       if ( nb_different != 0 ) { cv::imwrite (
        "test_image_result.png" , result ) ; }
          EXPECT_EQ  ( nb_different , 0 ) <<
             "the image differs from the reference: see test_image_result.png"
                 ;                  }
