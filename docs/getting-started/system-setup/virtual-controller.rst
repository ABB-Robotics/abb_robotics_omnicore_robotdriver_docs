.. meta::
   :description: Use a Virtual Controller in RobotStudio with OmniCore™ RobotDriver: the RWS port,
                 and connecting from another computer or WSL.

Virtual Controller
==================

A Virtual Controller in RobotStudio simulates a controller. Set it up as described in
:doc:`controller` and :doc:`certificates`, with the differences below.

Fix the RWS Port
----------------

A Virtual Controller selects its RWS port when it starts, typically ``80``. Fix it at ``443``,
RobotDriver's default, as on a Robot Controller:

1. Open ``appweb.conf`` in the RobotWare package folder:

   .. code-block:: text

      C:\Users\<user>\AppData\Local\ABB\RobotWare\<robotware-version>\system\

2. Replace ``ListenSecure -1`` with ``ListenSecure 443``.
3. Restart the Virtual Controller.

The change applies to every Virtual Controller that uses that RobotWare version.

Allow Remote Connections
------------------------

By default, a Virtual Controller only accepts connections from the computer that runs RobotStudio.

To run the application on another computer, or in WSL, allow its address:

1. On the computer that runs RobotStudio, create or edit this file:

   .. code-block:: text

      C:\Users\<user>\AppData\Roaming\ABB Industrial IT\Robotics IT\RobVC\vcconf.xml

   Give it this content:

   .. code-block:: xml

      <VCConfiguration>
        <RemoteVCConfiguration PublicationEnabled="true" />
        <hosts>
          <host ip="<application-ip>"/>
        </hosts>
      </VCConfiguration>

2. Replace ``<application-ip>`` with the IP address of the computer that runs the application, as
   the RobotStudio computer sees it.

   In WSL, this command shows the address:

   .. code-block:: bash

      ip -4 addr show eth0

3. Restart the Virtual Controller.
