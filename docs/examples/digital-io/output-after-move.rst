.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that waits for a move to
                 complete before setting a digital output, as for closing a gripper at a target.

Set an Output After a Move
==========================

This example sets a digital output once the robot has reached a target, as when closing a gripper.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/output-after-move-poster.jpg"
            aria-label="A robot moves down to a pick position, across to a place position, and
                        back up. A plot of the digital output shows it set once the robot stops at
                        the pick, and cleared once it stops at the place.">
       <source src="../../_static/video/output-after-move.mp4" type="video/mp4">
     </video>
     <figcaption>The output changes only after the robot has stopped at the target.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Moves the TCP down to a pick position with ``moveL()``, and waits for the move with
   ``get()``.
3. Sets ``<output-name>`` once the move is done.
4. Moves the TCP over to a place position, 0.24 m along y, and waits for the move.
5. Clears the output once the move is done, and moves the TCP back up to the start.

Replace ``<output-name>`` with the name of a digital output on the controller.

Replace the other placeholders, such as ``<robot-ip>``, as in
:doc:`../../getting-started/quick-start`.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         //========================================================================
         // Copyright 2026 ABB Robotics
         // SPDX-License-Identifier: Apache-2.0
         //========================================================================

         #include <iostream>

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         int main()
         {
           // Connect to the controller.
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           rd::Robot robot;
           robot.connect(config, "<username>", "<password>");

           // Pick and place 0.27 m below the TCP, 0.12 m either side of it along y.
           const rd::RobTarget start = robot.cRobT();
           rd::RobTarget above_pick = start;
           above_pick.pose.y -= 0.12f;
           above_pick.pose.z -= 0.15f;
           rd::RobTarget pick = above_pick;
           pick.pose.z -= 0.12f;
           rd::RobTarget above_place = start;
           above_place.pose.y += 0.12f;
           above_place.pose.z -= 0.15f;
           rd::RobTarget place = above_place;
           place.pose.z -= 0.12f;

           // Move down to the pick position, and wait for the move.
           robot.moveL(above_pick, rd::v100, rd::fine);
           robot.moveL(pick, rd::v100, rd::fine);

           // The fine move completed successfully. Set the output.
           robot.writeDigitalOutput("<output-name>", true);

           // Move over to the place position, and wait for the move.
           robot.moveL(above_pick, rd::v100, rd::fine);
           robot.moveL(above_place, rd::v100, rd::fine);
           robot.moveL(place, rd::v100, rd::fine);

           // Clear the output once the move is done, then move back up to the start.
           robot.writeDigitalOutput("<output-name>", false);
           robot.moveL(above_place, rd::v100, rd::fine);
           robot.moveL(start, rd::v100, rd::fine);
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import sys

         import pyomnicore_robotdriver as rd

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Pick and place 0.27 m below the TCP, 0.12 m either side of it along y.
         start = robot.c_rob_t()
         above_pick = rd.RobTarget(start.pose, start.config, start.external)
         above_pick.pose.y -= 0.12
         above_pick.pose.z -= 0.15
         pick = rd.RobTarget(above_pick.pose, above_pick.config, above_pick.external)
         pick.pose.z -= 0.12
         above_place = rd.RobTarget(start.pose, start.config, start.external)
         above_place.pose.y += 0.12
         above_place.pose.z -= 0.15
         place = rd.RobTarget(above_place.pose, above_place.config, above_place.external)
         place.pose.z -= 0.12

         # Move down to the pick position, and wait for the move.
         robot.move_l(above_pick, rd.v100, rd.fine)
         robot.move_l(pick, rd.v100, rd.fine)

         # The fine move completed successfully. Set the output.
         robot.write_digital_output("<output-name>", True)

         # Move over to the place position, and wait for the move.
         robot.move_l(above_pick, rd.v100, rd.fine)
         robot.move_l(above_place, rd.v100, rd.fine)
         robot.move_l(place, rd.v100, rd.fine)

         # Clear the output once the move is done, then move back up to the start.
         robot.write_digital_output("<output-name>", False)
         robot.move_l(above_place, rd.v100, rd.fine)
         robot.move_l(start, rd.v100, rd.fine)


.. note::

   Without the wait, the output would change before the robot reaches the target.
