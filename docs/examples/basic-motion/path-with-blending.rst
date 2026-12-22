.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that moves the TCP around a
                 square, blending through the corners with z50 zones.

Path With Blending
==================

This example moves the TCP around a 0.2 m square, and blends through the corners instead of
stopping at each one.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/path-with-blending-poster.jpg"
            aria-label="A robot traces a square with linear moves, and rounds each corner instead
                        of stopping at it.">
       <source src="../../_static/video/path-with-blending.mp4" type="video/mp4">
     </video>
     <figcaption>The zone blends the path through every corner.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Reads the position of the TCP with ``cRobT()``. The square is drawn below it.
3. Moves to the middle of the bottom edge of the square, and waits until the robot is there.
4. Moves to the four corners with ``moveL()`` and the zone ``z50``, without waiting.
5. Moves back to the middle of the bottom edge with the zone ``fine``, and waits until the robot is
   there.
6. Moves the TCP back up to where it started.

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

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         // Returns a copy of a target, moved by dy and dz along the world y and z axes, in m.
         rd::RobTarget offset(rd::RobTarget target, float dy, float dz)
         {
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

           // Read the position of the TCP. The square is drawn below it.
           const rd::RobTarget start = robot.cRobT();

           // Move to the middle of the bottom edge, and wait until the robot is there.
           robot.moveL(offset(start, 0.0f, -0.25f), rd::v100);

           // Move through the corners without waiting, so the robot blends through them.
           robot.moveL(offset(start, 0.1f, -0.25f), rd::v100, rd::z50);
           robot.moveL(offset(start, 0.1f, -0.05f), rd::v100, rd::z50);
           robot.moveL(offset(start, -0.1f, -0.05f), rd::v100, rd::z50);
           robot.moveL(offset(start, -0.1f, -0.25f), rd::v100, rd::z50);

           // Stop back at the middle of the bottom edge.
           robot.moveL(offset(start, 0.0f, -0.25f), rd::v100, rd::fine);

           // The fine move has completed. Move back up to the start.
           robot.moveL(start, rd::v100);
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import pyomnicore_robotdriver as rd


         def offset(target, dy, dz):
             """Return a copy of a target, moved by dy and dz along the world y and z axes, in m."""
             moved = rd.RobTarget(target.pose, target.config, target.external)
             moved.pose.y += dy
             moved.pose.z += dz
             return moved


         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Read the position of the TCP. The square is drawn below it.
         start = robot.c_rob_t()

         # Move to the middle of the bottom edge, and wait until the robot is there.
         robot.move_l(offset(start, 0.0, -0.25), rd.v100)

         # Move through the corners without waiting, so the robot blends through them.
         robot.move_l(offset(start, 0.1, -0.25), rd.v100, rd.z50)
         robot.move_l(offset(start, 0.1, -0.05), rd.v100, rd.z50)
         robot.move_l(offset(start, -0.1, -0.05), rd.v100, rd.z50)
         robot.move_l(offset(start, -0.1, -0.25), rd.v100, rd.z50)

         # Stop back at the middle of the bottom edge.
         robot.move_l(offset(start, 0.0, -0.25), rd.v100, rd.fine)

         # The fine move has completed. Move back up to the start.
         robot.move_l(start, rd.v100)


.. note::

   The robot blends only if the next move is submitted before the current one ends. Waiting on
   every move, as in :doc:`basic-move`, makes the robot stop at each corner, even with ``z50``.

   The square starts halfway along an edge, so that the robot also blends through the first corner.
