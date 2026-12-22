.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that reads the controller
                 state: the controller mode, whether the motors are on, and whether the path is
                 interrupted.

Read the State
==============

This example reads the controller state with ``getState()``.

The program does the following:

1. Connects to the controller.
2. Reads the controller state.
3. Prints whether the controller is in ``AutoEgmc`` mode, whether the motors are on, and whether
   the path is interrupted.

.. note::

   This example does not move the robot.

Replace the placeholders, such as ``<robot-ip>``, as in :doc:`../../getting-started/quick-start`.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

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

           // Read the controller state.
           const rd::RobotState state = robot.getState();

           // Moves run only in AutoEgmc mode, with the motors on.
           const bool auto_egmc = state.status.controller_mode == rd::ControllerMode::kAutoEgmc;
           const bool motors_on = state.status.power_state == rd::RobotPowerState::kMotorsOn;

           // Print the state.
           std::cout << "AutoEgmc mode: " << (auto_egmc ? "yes" : "no") << std::endl;
           std::cout << "Motors on: " << (motors_on ? "yes" : "no") << std::endl;
           std::cout << "Interrupted: " << (state.interrupted ? "yes" : "no") << std::endl;
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         # Connect to the controller.
         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

         # Read the controller state.
         state = robot.get_state()

         # Moves run only in AutoEgmc mode, with the motors on.
         auto_egmc = state.status.controller_mode == rd.ControllerMode.AutoEgmc
         motors_on = state.status.power_state == rd.RobotPowerState.MotorsOn

         # Print the state.
         print(f"AutoEgmc mode: {'yes' if auto_egmc else 'no'}")
         print(f"Motors on: {'yes' if motors_on else 'no'}")
         print(f"Interrupted: {'yes' if state.interrupted else 'no'}")
