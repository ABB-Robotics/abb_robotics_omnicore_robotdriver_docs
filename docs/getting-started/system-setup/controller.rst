.. meta::
   :description: Set up the OmniCore™ controller for OmniCore™ RobotDriver: the EGMC option, the
                 EGMC server, the UDP configuration, the firewall services and activating EGMC from
                 RAPID.

Controller Configuration
========================

Configure the controller in RobotStudio:

1. **Add the EGMC option.**

   In RobotStudio, open **Controller > Installation Manager**, and under **Engineering Tools**,
   select the EGM variant **3124-2 Externally Guided Motion & Command (EGMC)**.

   .. figure:: ../../_static/img/controller-egmc-option.png
      :class: screenshot
      :figclass: screenshot
      :alt: The Options tab of Modify Installation in RobotStudio, with Engineering Tools, 3124-x
            Externally Guided Motion (EGM) and the EGM Variant 3124-2 selected.
      :align: center

      **Engineering Tools > 3124-x Externally Guided Motion (EGM)**, with the variant **3124-2**.

2. **Enable the EGMC Server.**

   Open **Controller > Configuration > Communication > EGMC Server**, and set:

   * **Enabled**: ``Yes`` (default ``No``).
   * **Port**: the TCP port of the EGMC OPC UA server, from 1 to 65535 (default ``4841``).

   .. figure:: ../../_static/img/controller-egmc-server.png
      :class: screenshot
      :figclass: screenshot
      :alt: The EGMC Server type in RobotStudio's Communication configuration, with Enabled set to
            Yes and Port set to 4841.
      :align: center

      **Controller > Configuration > Communication > EGMC Server**

   For all EGMC Server parameters, see *Application manual - Externally Guided Motion & Command*
   (`ABB Library - 3HAC102758-001 <https://library.abb.com/d/3HAC102758-001>`_).

3. **Configure UDP.**

   Position Guidance and Position Stream exchange data at up to 250 Hz, so they need a stable,
   high-quality network connection.

   Open **Controller > Configuration > Communication > UDP Unicast Device**, and check or set:

   * **Name**: ``EgmcUdpUc_`` followed by the robot's mechanical unit name (default
     ``EgmcUdpUc_ROB_1``).
   * **Type**: ``UDPUC``, the only type available.
   * **Remote Address**: the IP address of the external computer (default ``127.0.0.1``, which
     only works with a Virtual Controller on the same computer).
   * **Remote Port Number**: a UDP port on the external computer (default ``6511``).
   * **Local Port Number**: a UDP port on the controller (default ``6598``).

   .. figure:: ../../_static/img/controller-udp.png
      :class: screenshot
      :figclass: screenshot
      :alt: The UDP Unicast Device type in RobotStudio's Communication configuration, with the
            device EgmcUdpUc_ROB_1 of type UDPUC, Remote Port Number 6511 and Local Port Number
            6598.
      :align: center

      **Controller > Configuration > Communication > UDP Unicast Device**

4. **Allow the services in the firewall.**

   Open **Controller > Configuration > Communication > Firewall Manager**.

   For each of these services, set **Enable on Public Network** or **Enable on Private Network** to
   ``Yes``, for the network the external computer is on:

   * ``EgmcOpcUa``: the EGMC OPC UA server port.
   * ``UDPUC``: the UDP ports.

   .. figure:: ../../_static/img/controller-firewall.png
      :class: screenshot
      :figclass: screenshot
      :alt: The Firewall Manager type in RobotStudio's Communication configuration, with EgmcOpcUa
            and UDPUC enabled on the public and private networks.
      :align: center

      **Controller > Configuration > Communication > Firewall Manager**

   .. important::

      Also allow the ports through the host firewall on the external computer, and through any
      network firewall between the external computer and the controller.

5. **Restart the controller.**

   The EGMC Server, UDP Unicast Device and Firewall Manager settings take effect after a warm
   restart.

6. **Load a RAPID program that activates EGMC.**

   Load a program that calls ``EGMCActivate`` in the RAPID motion task. The controller can
   receive commands and references from RobotDriver only while the program runs with EGMC active.

   .. important::

      Only a control station with write access, such as the FlexPendant, can switch the motors on
      or start the RAPID program.

   This is a minimal example:

   .. code-block:: text

      PROC main()
        EGMCActivate \On;
        WHILE TRUE DO
          WaitTime 0.5;
        ENDWHILE
      ENDPROC
