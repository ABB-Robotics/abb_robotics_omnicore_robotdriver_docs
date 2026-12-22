.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that streams pose references
                 with Position Guidance, moving the flange along a spiral.

Pose Streaming
==============

This example streams pose references with Position Guidance. The flange moves along a
spiral in the vertical plane, which grows to a 0.12 m radius over three turns.

.. raw:: html

   <figure class="video">
     <video controls autoplay loop muted playsinline width="100%"
            poster="../../_static/video/pose-streaming-poster.jpg"
            aria-label="A robot follows streamed pose references, so the flange traces a spiral in
                        the vertical plane that grows over three turns.">
       <source src="../../_static/video/pose-streaming.mp4" type="video/mp4">
     </video>
     <figcaption>A pose reference is streamed every 4 ms.</figcaption>
   </figure>

The program does the following:

1. Connects to the controller.
2. Moves every joint to 0 rad except joint 5, which turns the tool to point down, with
   ``moveAbsJ()``.
3. Moves the flange 0.15 m down with ``moveL()``, to leave room for the spiral.
4. Reads the start pose of the flange with ``waitForFeedback()``.
5. Activates pose guidance with ``activatePoseGuidance()``, and starts it with ``run()``.
6. For 18 s, waits for each feedback packet with ``guidance.waitForNextFeedback()``, and answers it with a
   pose reference with ``setReference()``.
7. Stops guidance, and moves the flange back up with ``moveL()``.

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

         #include <chrono>
         #include <cmath>
         #include <iostream>

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         constexpr double kPi = 3.14159265358979323846;
         constexpr double kOmega = 2.0 * kPi / 6.0;   // One turn in 6 s [rad/s]
         constexpr double kRadiusRate = 0.12 / 18.0;  // 0.12 m after three turns, in 18 s [m/s]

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

           // Move 0.15 m down, to leave room for the spiral.
           const rd::RobTarget top = robot.cRobT();
           rd::RobTarget centre = top;
           centre.pose.z -= 0.15f;
           robot.moveL(centre, rd::v100);

           // Read the start pose of the flange.
           const auto feedback = robot.waitForFeedback(std::chrono::seconds(1));
           if (!feedback || !feedback->pose.has_tcp)
           {
             std::cerr << "No pose received within 1 s." << std::endl;
             return 1;
           }
           const rd::Pose start = feedback->pose.tcp;

           // Raise the correction limits.
           rd::GuidanceConfig guidance_config;
           guidance_config.max_pos_deviation = kPi;          // 180 deg [rad]
           guidance_config.max_speed_deviation = kPi * 50.0 / 180.0;  // 50 deg/s [rad/s]

           // Activate guidance in pose mode, and start it.
           rd::PoseGuidance guidance = robot.activatePoseGuidance(guidance_config);
           guidance.run();

           // Stream one reference every 4 ms, for 18 s.
           for (int step = 0; step < 4500; ++step)
           {
             // Wait for the measured position, then answer it with the next reference.
             if (!guidance.waitForNextFeedback(std::chrono::milliseconds(100)))
             {
               std::cerr << "Timed out waiting for guidance feedback." << std::endl;
               return 1;
             }

             const double time = step * 0.004;
             const double angle = kOmega * time;
             const double radius = kRadiusRate * time;

             // The flange circles in the vertical y-z plane while the radius grows from zero.
             rd::GuidancePoseReference reference;
             reference.pose = start;
             reference.pose.y += radius * std::cos(angle);
             reference.pose.z += radius * std::sin(angle);

             // The velocity has a part from turning and a part from the growing radius.
             const double turn = radius * kOmega;
             reference.velocity.linear_y = kRadiusRate * std::cos(angle) - turn * std::sin(angle);
             reference.velocity.linear_z = kRadiusRate * std::sin(angle) + turn * std::cos(angle);
             reference.has_velocity = true;

             guidance.setReference(reference);
           }

           // Stop guidance, then move back up.
           guidance.stop();
           robot.moveL(top, rd::v100);
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # =========================================================================
         # Copyright 2026 ABB Robotics
         # SPDX-License-Identifier: Apache-2.0
         # =========================================================================

         import math
         import sys

         import pyomnicore_robotdriver as rd

         OMEGA = 2.0 * math.pi / 6.0  # One turn in 6 s [rad/s]
         RADIUS_RATE = 0.12 / 18.0  # 0.12 m after three turns, in 18 s [m/s]

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Move every joint to 0 rad except J5, which turns the tool to point down.
         home = rd.JointTarget(rd.RobotJointPositions(0.0, 0.0, 0.0, 0.0, 1.5708, 0.0))
         robot.move_abs_j(home, rd.v100)

         # Move 0.15 m down, to leave room for the spiral.
         top = robot.c_rob_t()
         centre = rd.RobTarget(top.pose, top.config, top.external)
         centre.pose.z -= 0.15
         robot.move_l(centre, rd.v100)

         # Read the start pose of the flange.
         feedback = robot.wait_for_feedback(1.0)
         if feedback is None or not feedback.pose.has_tcp:
             sys.exit("No pose received within 1 s.")
         start = feedback.pose.tcp

         # Raise the correction limits.
         guidance_config = rd.GuidanceConfig()
         guidance_config.max_pos_deviation = math.radians(180.0)
         guidance_config.max_speed_deviation = math.radians(50.0)

         # Activate guidance in pose mode, and start it.
         guidance = robot.activate_pose_guidance(guidance_config)
         guidance.run()

         # Stream one reference every 4 ms, for 18 s.
         for step in range(4500):
             # Wait for the measured position, then answer it with the next reference.
             if guidance.wait_for_next_feedback(0.1) is None:
                 guidance.stop()
                 sys.exit("Timed out waiting for guidance feedback.")

             time = step * 0.004
             angle = OMEGA * time
             radius = RADIUS_RATE * time

             # The flange circles in the vertical y-z plane while the radius grows from zero.
             reference = rd.GuidancePoseReference()
             reference.pose = rd.Pose(
                 start.x,
                 start.y + radius * math.cos(angle),
                 start.z + radius * math.sin(angle),
                 start.u0,
                 start.u1,
                 start.u2,
                 start.u3,
             )

             # The velocity has a part from turning and a part from the growing radius.
             turn = radius * OMEGA
             reference.velocity.linear_y = RADIUS_RATE * math.cos(angle) - turn * math.sin(angle)
             reference.velocity.linear_z = RADIUS_RATE * math.sin(angle) + turn * math.cos(angle)
             reference.has_velocity = True

             guidance.set_reference(reference)

         # Stop guidance, then move back up.
         guidance.stop()
         robot.move_l(top, rd.v100)
