.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that stops the robot on its
                 path with stopMove, and resumes it with startMove.

Pause and Resume
================

This example stops the robot on its path, and resumes it.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/pause-and-resume-poster.jpg"
            aria-label="A robot traces a diamond, stops partway along the second edge, waits, then
                        resumes and completes the diamond.">
       <source src="../../_static/video/pause-and-resume.mp4" type="video/mp4">
     </video>
     <figcaption>stopMove() stops the robot on its path. startMove() resumes it.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Submits four moves around a diamond with ``asyncMoveL()``, the same as in
   :doc:`asynchronous-moves`.
3. Once the second move is half done, stops the robot with ``stopMove()``.
4. After 1.5 s, resumes with ``startMove()``.
5. Waits until the robot is back at the start.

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

           // Once the second move is half done, stop the robot on its path.
           while (moves[1].progress() < 50.0f)
           {
             std::this_thread::sleep_for(std::chrono::milliseconds(10));
           }
           robot.stopMove().get();

           // After 1.5 s, resume the path.
           std::this_thread::sleep_for(std::chrono::milliseconds(1500));
           robot.startMove().get();

           // Wait until the robot is back at the start.
           moves.back().get();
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

         # Once the second move is half done, stop the robot on its path.
         while moves[1].get_progress() < 50.0:
             time.sleep(0.01)
         robot.stop_move().result()

         # After 1.5 s, resume the path.
         time.sleep(1.5)
         robot.start_move().result()

         # Wait until the robot is back at the start.
         moves[-1].result()
