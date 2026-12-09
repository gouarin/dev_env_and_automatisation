// SPDX-License-Identifier: BSD-3-Clause
// Copyright 2023 SPLINART TEAM. All rights reserved.

#include <xtensor/generators/xrandom.hpp>
#include <xtensor/views/xview.hpp>

#include <splinart/shapes.hpp>

namespace splinart {

            Circle::Circle   (
         const  xt::xtensor_fixed
       < double , xt::xshape < 2 >>
     &   center  ,  double  radius  ,
    std::size_t  npoints  )  : theta (
   xt::linspace  < double > ( 0. , 2. *
  xt::numeric_constants < double >::PI ,
 npoints  ) ) , path ( xt::empty < double
 >  (  std::array  <  std::size_t , 2 > {
 npoints  ,  2  } ) ) { xt::view ( path ,
 xt::all  (  )  ,  0  )  = center [ 0 ] +
 radius  * xt::cos ( theta ) ; xt::view (
  path  , xt::all ( ) , 1 ) = center [ 1
   ]  +  radius * xt::sin ( theta ) ; }

                    std::vector < Circle >
                random_circles  (  std::size_t
             nb_circles  ,  bool random_color ) {
           // Draw all the random numbers here, in a fixed order: the image only depends
         // on the seed
       const xt::xtensor < double , 2 > centers = 0.3 +
      0.4  *  xt::random::rand < double > ( std::array <
    std::size_t  ,  2  >  {  nb_circles  , 2UL } ) ; const
    xt::xtensor  <  double  ,  1  >  radii  =  0.2 + 0.1 *
   xt::random::rand    <              double > ( std::array
  <  std::size_t , 1 >                  {  nb_circles  } ) ;
  std::vector       <                    Circle  > circles ;
 circles . reserve (                      nb_circles  ) ; for
 (  std::size_t i =                        0 ; i < nb_circles
 ; ++ i ) { circles                        .  emplace_back  (
 xt::view ( centers                        ,  i ) , radii ( i
 )  ,  75 ) ; } if (                      random_color   )  {
  const xt::xtensor <                    double , 2 > colors
  = xt::random::rand <                  double      >      (
   std::array          <              std::size_t  ,  2 > {
    nb_circles  ,  3UL } ) ; for ( std::size_t i = 0 ; i <
    nb_circles ; ++ i ) { xt::view ( circles [ i ] . color
      ,  xt::range ( 0 , 3 ) ) = xt::view ( colors , i )
       ;     }     }     return     circles     ;     }
         } // namespace splinart
