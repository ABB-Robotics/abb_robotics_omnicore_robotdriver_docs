.. meta::
   :description: An OmniCore™ RobotDriver example in C++ and Python that lists the digital signals
                 of the controller, reads the inputs, and writes an output and reads it back.

Read and Write Signals
======================

This example reads the digital inputs, then writes a digital output and reads it back.

The program does the following:

1. Connects to the controller.
2. Lists the digital inputs with ``getDigitalInputs()``, and reads and prints each one with
   ``readDigitalInput()``.
3. Reads ``<output-name>`` with ``readDigitalOutput()``.
4. Writes the opposite value with ``writeDigitalOutput()``, and reads the output back.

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
         #include <string>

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

           // Read and print every input.
           for (const rd::DigitalSignalInput& signal : robot.getDigitalInputs())
           {
             const bool value = robot.readDigitalInput(signal.name);
             std::cout << signal.name << ": " << value << std::endl;
           }

           // Read the output.
           const std::string output = "<output-name>";
           const bool value = robot.readDigitalOutput(output);
           std::cout << output << ": " << value << std::endl;

           // Write the opposite value.
           robot.writeDigitalOutput(output, !value);

           // Read the output back.
           const bool written = robot.readDigitalOutput(output);
           std::cout << output << ": " << written << std::endl;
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

         # Read and print every input.
         for signal in robot.get_digital_inputs():
             value = robot.read_digital_input(signal.name)
             print(f"{signal.name}: {int(value)}")

         # Read the output.
         output = "<output-name>"
         value = robot.read_digital_output(output)
         print(f"{output}: {int(value)}")

         # Write the opposite value.
         robot.write_digital_output(output, not value)

         # Read the output back.
         written = robot.read_digital_output(output)
         print(f"{output}: {int(written)}")
