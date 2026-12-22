.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that discards the remaining
                 moves with clearPath, then restarts motion with startMove.

Clear the Path
==============

This example stops the robot and discards the moves that it has not yet completed.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/clear-the-path-poster.jpg"
            aria-label="A robot traces a diamond, stops partway along the third edge, and discards
                        the rest of the path. The drawing ends where the robot stopped.">
       <source src="../../_static/video/clear-the-path.mp4" type="video/mp4">
     </video>
     <figcaption>clearPath() discards the remaining moves. Then a new move runs.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Submits four moves around a diamond with ``asyncMoveL()``, the same as in
   :doc:`asynchronous-moves`.
3. Once the third move is half done, calls ``stopMove()`` and waits for the robot to stop, then
   discards the remaining moves with ``clearPath()``.
4. After 1 s, restarts motion with ``startMove()``.
5. Moves the TCP back to the start.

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

           // Once the third move is half done, stop and discard the remaining moves.
           while (moves[2].progress() < 50.0f)
           {
             std::this_thread::sleep_for(std::chrono::milliseconds(10));
           }
           robot.stopMove().get();
           robot.clearPath();

           // After 1 s, restart motion, then move back to the start.
           std::this_thread::sleep_for(std::chrono::seconds(1));
           robot.startMove().get();
           robot.moveL(start, rd::v100);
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

         # Once the third move is half done, stop and discard the remaining moves.
         while moves[2].get_progress() < 50.0:
             time.sleep(0.01)
         robot.stop_move().result()
         robot.clear_path()

         # After 1 s, restart motion, then move back to the start.
         time.sleep(1)
         robot.start_move().result()
         robot.move_l(start, rd.v100)

.. note::

   The robot stays stopped after ``clearPath()``. Call ``startMove()`` before the next move.
