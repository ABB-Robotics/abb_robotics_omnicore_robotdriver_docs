.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that defines a custom tool and
                 work object, and traces the edges of a table with targets expressed in them.

Tool and Work Object
====================

This example defines a ``Tool`` and a ``WorkObject``, and traces the edges of a table with targets
expressed in them.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/tool-and-work-object-poster.jpg"
            aria-label="A robot holding MyTool moves above the propeller table, then traces the
                        four edges of the tabletop with the tip of the tool, and moves back.">
       <source src="../../_static/video/tool-and-work-object.mp4" type="video/mp4">
     </video>
     <figcaption>The tip of MyTool traces targets in the table work object.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Moves every joint to 0 rad, the calibration position.
3. Moves to 50 mm above the first corner of the table with ``moveJ()``.
4. Traces the four edges of the tabletop with ``moveL()``.
5. Moves up, and back to the calibration position.

The tool and work object match MyTool and the propeller table from the Training Objects library of
RobotStudio. To run the example there, import both, attach MyTool to the robot flange, and
leave the table at its imported position.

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

           // The tool: MyTool.
           const rd::Tool my_tool{
               true,  // Held by the robot
               {0.031792631f, 0.0f, 0.229638935f, 0.9455185756f, 0.0f, 0.3255681545f, 0.0f},  // TCP
               {
                   {0.0f, 0.0f, 0.001f, 1.0f, 0.0f, 0.0f, 0.0f},  // Center of gravity
                   1.0f,                                          // Mass [kg]
                   0.0f, 0.0f, 0.0f,                              // Inertia [kg*m^2]
               }};

           // The work object: the first corner of the table.
           const rd::WorkObject table{
               {0.425f, -0.150f, 0.308f, 1.0f, 0.0f, 0.0f, 0.0f},  // User frame
               {},                                                 // Object frame
           };

           // Targets in the table frame, with the tool pointing down.
           const rd::JointTarget home{};
           const rd::RobTarget above{{0.0f, 0.0f, 0.05f, 0.0f, 0.0f, 1.0f, 0.0f}, {}};
           const std::array corners = {
               rd::RobTarget{{0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f}, {}},
               rd::RobTarget{{0.4f, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f}, {}},
               rd::RobTarget{{0.4f, 0.3f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f}, {}},
               rd::RobTarget{{0.0f, 0.3f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f}, {}},
               rd::RobTarget{{0.0f, 0.0f, 0.0f, 0.0f, 0.0f, 1.0f, 0.0f}, {}},
           };

           // Move to the calibration position, then above the first corner.
           robot.moveAbsJ(home, rd::v100, rd::fine, my_tool, table);
           robot.moveJ(above, rd::v100, rd::fine, my_tool, table);

           // Trace the edges of the tabletop.
           for (const rd::RobTarget& corner : corners)
           {
             robot.moveL(corner, rd::v100, rd::fine, my_tool, table);
           }

           // Move up, then back to the calibration position.
           robot.moveL(above, rd::v100, rd::fine, my_tool, table);
           robot.moveAbsJ(home, rd::v100, rd::fine, my_tool, table);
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

         # The tool: MyTool.
         my_tool = rd.Tool(
             True,  # Held by the robot
             rd.Pose(0.031792631, 0.0, 0.229638935, 0.9455185756, 0.0, 0.3255681545, 0.0),  # TCP
             rd.Load(
                 rd.Pose(0.0, 0.0, 0.001, 1.0, 0.0, 0.0, 0.0),  # Center of gravity
                 1.0,  # Mass [kg]
                 0.0, 0.0, 0.0,  # Inertia [kg*m^2]
             ),
         )

         # The work object: the first corner of the table.
         table = rd.WorkObject(
             rd.Pose(0.425, -0.150, 0.308, 1.0, 0.0, 0.0, 0.0),  # User frame
             rd.Pose(),  # Object frame
         )

         # Targets in the table frame, with the tool pointing down.
         home = rd.JointTarget()
         above = rd.RobTarget(rd.Pose(0.0, 0.0, 0.05, 0.0, 0.0, 1.0, 0.0))
         corners = [
             rd.RobTarget(rd.Pose(0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0)),
             rd.RobTarget(rd.Pose(0.4, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0)),
             rd.RobTarget(rd.Pose(0.4, 0.3, 0.0, 0.0, 0.0, 1.0, 0.0)),
             rd.RobTarget(rd.Pose(0.0, 0.3, 0.0, 0.0, 0.0, 1.0, 0.0)),
             rd.RobTarget(rd.Pose(0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0)),
         ]

         # Move to the calibration position, then above the first corner.
         robot.move_abs_j(home, rd.v100, rd.fine, my_tool, table)
         robot.move_j(above, rd.v100, rd.fine, my_tool, table)

         # Trace the edges of the tabletop.
         for corner in corners:
             robot.move_l(corner, rd.v100, rd.fine, my_tool, table)

         # Move up, then back to the calibration position.
         robot.move_l(above, rd.v100, rd.fine, my_tool, table)
         robot.move_abs_j(home, rd.v100, rd.fine, my_tool, table)
