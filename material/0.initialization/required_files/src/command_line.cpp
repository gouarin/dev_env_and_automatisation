// SPDX-License-Identifier: BSD-3-Clause
// Copyright 2023 SPLINART TEAM. All rights reserved.

#include <ctime>
#include <iostream>
#include <string>

#include <xtensor/generators/xrandom.hpp>

#include <CLI/CLI.hpp>
#include <splinart/build_img.hpp>
#include <splinart/imshow.hpp>
#include <splinart/shapes.hpp>

                        int  main ( int argc ,
                   char  * argv [ ] ) { std::size_t
                img_size    =   1000   ;   std::size_t
             nb_circles  =  1  ; std::size_t nb_samples =
           10000  ;  bool  has_random_color  = false ; auto
         seed  = static_cast < xt::random::seed_type > ( time
        (  nullptr  )  ) ; std::string output ; CLI::App app {
      "splinart-cpp"  }  ;  app  .  add_option  ( "--img-size" ,
     img_size  ,  "The size of the square image in pixels"  )  ->
    capture_default_str  ( ) ; app . add_option ( "--nb-circles" ,
   nb_circles  , "The number of circles" ) -> capture_default_str (
   )   ;   app   .  add_option  (  "--nb-samples"  ,  nb_samples  ,
  "The number of times the spline is plotted"          )          ->
  capture_default_str  (  )  ;  app  . add_flag ( "--random-color" ,
 has_random_color  ,  "The circle color are randomly selected"  )  ->
 capture_default_str  (  )  ;  app  .  add_option ( "--seed" , seed ,
 "The seed of the random generator: the same seed gives the "
 "same image (default: the current time)"  )  ;  app  .  add_option (
 "--output"                 ,                 output                ,
  "Save the image in this file (png, jpg...) instead of showing it"
  )    ;    CLI11_PARSE    (    app    ,    argc    ,   argv   )   ;

   xt::random::seed     (    seed    )    ;    auto    circles    =
    splinart::random_circles  (  nb_circles , has_random_color ) ;
     auto  img  = splinart::build_img ( { img_size , img_size } ,
      circles  ,  nb_samples  )  ;  if  ( output . empty ( ) ) {
        splinart::imshow   (   img   )   ;   }  else  if  (  !
         splinart::imwrite  ( output , img ) ) { std::cerr <<
           "Cannot write the image in " << output << '\n' ;
             return    1    ;    }    return    0   ;   }
