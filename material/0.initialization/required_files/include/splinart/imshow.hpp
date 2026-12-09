// SPDX-License-Identifier: BSD-3-Clause
// Copyright 2023 SPLINART TEAM. All rights reserved.

#pragma once

#include <string>

#include <opencv2/opencv.hpp>

#include <xtensor/containers/xtensor.hpp>

namespace splinart {

/// Show the result image using the imshow function of OpenCV
///
/// @param img The image to draw
///
        inline    void
     imshow ( xt::xtensor
    < double , 3 > & img )
  { auto width = img . shape
  (  0 ) ; auto height = img
 .  shape ( 1 ) ; cv::Mat M (
 width       ,  height      ,
 CV_64FC4   ,  static_cast  <
  void  * > ( img . data ( )
  )   )   ;   cv::imshow   (
    "splinart"  ,  M  )  ;
     cv::waitKey  ( 0 ) ;
        }

/// Convert the image into an OpenCV matrix with 8 bits per channel
///
/// @param img The image to convert
///
           inline   cv::Mat
        to_mat ( xt::xtensor <
      double  ,  3  >  & img ) {
    const  int width = static_cast
   <  int > ( img . shape ( 0 ) ) ;
  const  int  height = static_cast <
 int  >  ( img .      shape ( 1 ) ) ;
 const cv::Mat          M  (  width ,
 height      ,          CV_64FC4    ,
 static_cast <          void  *  >  (
 img  . data ( )      )  )  ; cv::Mat
  result  ; M . convertTo ( result ,
   CV_8UC4 , 255. ) ; return result
    ;                            }

/// Save the image in a file whose extension gives the format (png, jpg...)
///
/// @param filename The name of the file
///
/// @param img The image to save
///
/// @return true if the file was written
///
      inline    bool
    imwrite   (  const
   std::string        &
  filename , xt::xtensor
 < double , 3 > & img ) {
 return   cv::imwrite   (
 filename  , to_mat ( img
  )      )      ;      }
   } // namespace splinart
