.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that moves the robot to a home
                 position with moveAbsJ, then moves the TCP around the outline of a house with
                 moveL.

Basic Move
==========

This example moves the robot to a joint target with ``moveAbsJ()``, then moves the TCP around the
outline of a house with ``moveL()``.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/basic-move-poster.jpg"
            aria-label="A robot moves to a joint target, then traces the outline of a house with
                        linear moves, stopping at each corner.">
       <source src="../../_static/video/basic-move.mp4" type="video/mp4">
     </video>
     <figcaption>Each move is waited for before the next one is sent.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Moves every joint to 0 rad except joint 5, which turns the tool to point down, with
   ``moveAbsJ()``.
3. Reads the position of the TCP with ``cRobT()``.
4. Moves the TCP around the outline of a 0.2 m wide house below that position with
   ``moveL()``, and back to where it started.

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

         int main()
         {
           // Connect to the controller.
           rd::ConnectionConfig config;
           config.ip_address = "<robot-ip>";
           config.certificate_store_path = "<path-to-certs>";

           rd::Robot robot;
           robot.connect(config, "<username>", "<password>");

           // Move every joint to 0 rad except J5, which turns the tool to point down.
           const rd::JointTarget home{{0.0f, 0.0f, 0.0f, 0.0f, 1.5708f, 0.0f}};
           robot.moveAbsJ(home, rd::v100);

           // Read the position of the TCP. The house is drawn below it, and the robot returns here.
           const rd::RobTarget start = robot.cRobT();

           // The corners of the house along y and z, from the bottom left round to it again, in m.
           const float corners[][2] = {
               {-0.1f, -0.25f},  // Bottom left
               {0.1f, -0.25f},   // Bottom right
               {0.1f, -0.05f},   // Top right
               {0.0f, 0.05f},    // Roof
               {-0.1f, -0.05f},  // Top left
               {-0.1f, -0.25f},  // Bottom left
           };

           // Move to each corner, and wait until the robot is there.
           for (const auto& corner : corners)
           {
             rd::RobTarget target = start;
             target.pose.y += corner[0];
             target.pose.z += corner[1];
             robot.moveL(target, rd::v100);
           }

           // Move back up to the start.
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

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Move every joint to 0 rad except J5, which turns the tool to point down.
         home = rd.JointTarget(rd.RobotJointPositions(0.0, 0.0, 0.0, 0.0, 1.5708, 0.0))
         robot.move_abs_j(home, rd.v100)

         # Read the position of the TCP. The house is drawn below it, and the robot returns here.
         start = robot.c_rob_t()

         # The corners of the house along y and z, from the bottom left round to it again, in m.
         corners = [
             (-0.1, -0.25),  # Bottom left
             (0.1, -0.25),  # Bottom right
             (0.1, -0.05),  # Top right
             (0.0, 0.05),  # Roof
             (-0.1, -0.05),  # Top left
             (-0.1, -0.25),  # Bottom left
         ]

         # Move to each corner, and wait until the robot is there.
         for dy, dz in corners:
             target = rd.RobTarget(start.pose, start.config, start.external)
             target.pose.y += dy
             target.pose.z += dz
             robot.move_l(target, rd.v100)

         # Move back up to the start.
         robot.move_l(start, rd.v100)


.. note::

   In Python, assigning a target to a new name does not copy it. The program therefore creates
   ``target`` as a new ``RobTarget``.
