.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that submits moves with
                 asyncMoveL, follows their progress while the robot moves, then waits for the
                 last one.

Asynchronous Moves
==================

This example submits moves with ``asyncMoveL()``, and does other work while the robot moves.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/asynchronous-moves-poster.jpg"
            aria-label="A robot traces a diamond with four linear moves, all submitted before the
                        robot starts moving.">
       <source src="../../_static/video/asynchronous-moves.mp4" type="video/mp4">
     </video>
     <figcaption>All four moves are queued before the first one runs.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Reads the position of the TCP with ``cRobT()``.
3. Submits four moves around a diamond with ``asyncMoveL()``, from the TCP down and back up.
   The diamond is 0.3 m tall and 0.18 m wide. One side corner is 0.06 m further from the robot,
   and the other 0.06 m closer.
4. While the robot moves, prints each move's progress using C++ ``progress()`` or Python
   ``get_progress()``.
5. Waits for the last move with ``get()``.

Replace the placeholders, such as ``<robot-ip>``, as in :doc:`../../getting-started/quick-start`.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         //========================================================================
         // Copyright 2026 ABB Robotics
         // SPDX-License-Identifier: Apache-2.0
         //========================================================================

         #include <array>
         #include <chrono>
         #include <iostream>
         #include <thread>

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Returns a copy of a target, moved by dx, dy and dz along the world axes, in m.
         rd::RobTarget offset(rd::RobTarget target, float dx, float dy, float dz)
         {
           target.pose.x += dx;
           target.pose.y += dy;
           target.pose.z += dz;
           return target;
         }

         int main()
         {
           // Connect to the controller.
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           rd::Robot robot;
           robot.connect(config, "<username>", "<password>");

           // The diamond starts and ends at the current position of the TCP, its top corner.
           const rd::RobTarget start = robot.cRobT();

           // Submit the diamond without waiting.
           const std::array moves = {
               robot.asyncMoveL(offset(start, 0.06f, 0.09f, -0.15f), rd::v100),
               robot.asyncMoveL(offset(start, 0.0f, 0.0f, -0.3f), rd::v100),
               robot.asyncMoveL(offset(start, -0.06f, -0.09f, -0.15f), rd::v100),
               robot.asyncMoveL(start, rd::v100),
           };

           // Print the progress of the moves while the robot moves.
           for (int i = 0; i < 2; ++i)
           {
             std::this_thread::sleep_for(std::chrono::seconds(1));

             for (std::size_t m = 0; m < moves.size(); ++m)
             {
               std::cout << "Move " << m + 1 << " [%]: " << moves[m].progress() << std::endl;
             }
           }

           // Wait for the last move.
           moves.back().get();
           std::cout << "Diamond complete." << std::endl;
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import time

         import pyomnicore_robotdriver as rd


         def offset(target, dx, dy, dz):
             """Return a copy of a target, moved by dx, dy and dz along the world axes, in m."""
             moved = rd.RobTarget(target.pose, target.config, target.external)
             moved.pose.x += dx
             moved.pose.y += dy
             moved.pose.z += dz
             return moved


         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # The diamond starts and ends at the current position of the TCP, its top corner.
         start = robot.c_rob_t()

         # Submit the diamond without waiting.
         moves = [
             robot.async_move_l(offset(start, 0.06, 0.09, -0.15), rd.v100),
             robot.async_move_l(offset(start, 0.0, 0.0, -0.3), rd.v100),
             robot.async_move_l(offset(start, -0.06, -0.09, -0.15), rd.v100),
             robot.async_move_l(start, rd.v100),
         ]

         # Print the progress of the moves while the robot moves.
         for _ in range(2):
             time.sleep(1)

             for number, move in enumerate(moves, start=1):
                 print(f"Move {number} [%]: {move.get_progress()}")

         # Wait for the last move.
         moves[-1].result()
         print("Diamond complete.")
