.. meta::
   :description: Set up the OPC UA certificate store for OmniCore™ RobotDriver and trust the client
                 and controller certificates in both directions.

Certificate Management
======================

OmniCore™ RobotDriver and the controller each have a certificate, and each must trust the other's
before they can connect. RobotDriver's certificate is the client certificate, and the controller's
is the server certificate.

.. important::

   Set the controller's date, time and time zone correctly before you start. Each certificate is
   valid only for a defined period. If the controller's clock is incorrect, a valid certificate can
   appear not yet valid or expired, and the connection fails.

Client Certificate
------------------

RobotDriver stores its own certificate, together with the controller certificates that it
receives, in a folder on the external computer called the certificate store.

Specify the path to the certificate store when you connect:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         rd::ConnectionConfig config;
         config.ip_address = "<robot-ip>";
         config.certificate_store_path = "<path-to-certs>";

         rd::Robot robot;
         robot.connect(config, "<username>", "<password>");

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         config = rd.ConnectionConfig()
         config.ip_address = "<robot-ip>"
         config.certificate_store_path = "<path-to-certs>"

         robot = rd.Robot()
         robot.connect(config, "<username>", "<password>")

RobotDriver creates the store if it is missing, with three folders:

* ``own/``: RobotDriver's certificate and private key.
* ``trusted/``: the controller certificates that RobotDriver trusts.
* ``rejected/``: the controller certificates that RobotDriver does not trust yet.

On the first connection, RobotDriver generates a self-signed certificate in ``own/``, valid for one
year, and reuses it on later connections.

Use an Existing Certificate
^^^^^^^^^^^^^^^^^^^^^^^^^^^

To use an existing certificate instead of the generated one, save these files in ``own/`` before
the first connection:

* ``cert_client_self_signed.der``: the certificate, in DER format, with an application URI in its
  subject alternative name.
* ``private_key_client_self_signed.der``: its RSA private key, of 2048 to 4096 bits, in DER format.

Server Certificate
------------------

The controller creates a self-signed certificate when its OPC UA server first runs, and keeps it in
``opcua_server_store``. To view or replace it, in RobotStudio, right-click the controller in the
**Controller** tab, and select **Properties > Manage Certificates**.

.. figure:: ../../_static/img/certs-manage-server.png
   :class: screenshot
   :figclass: screenshot
   :alt: The Manage Certificates page in RobotStudio, with opcua_server_store selected and the
         controller's certificate listed, and the View details, Replace certificate and Restore to
         default buttons.
   :align: center

   The controller's certificate in **opcua_server_store**.

.. _certificates-connection:

Trust the Certificates
----------------------

The controller must trust RobotDriver's certificate before RobotDriver receives the controller's
certificate, so complete these steps in this order:

1. Run your application. The connection fails, and the controller saves RobotDriver's certificate
   in its ``rejected`` folder.
2. On the controller, move RobotDriver's certificate from **OPCUAServerCerts/rejected** to
   **OPCUAServerCerts/trusted**.

   It is the same file as ``own/cert_client_self_signed.der`` in RobotDriver's certificate store.

   In RobotStudio, open **Controller > File Transfer**, cut the certificate from
   **OPCUAServerCerts/rejected**, and paste it into **OPCUAServerCerts/trusted**.

   .. figure:: ../../_static/img/certs-move-robotstudio.png
      :alt: Two RobotStudio Controller Explorer views: Cut selected on RobotDriver's certificate in
            OPCUAServerCerts/rejected, then Paste selected in the empty OPCUAServerCerts/trusted.
      :align: center
      :figclass: screenshot

   Or, on the FlexPendant, open **File Explorer**, and move the certificate the same way.

   .. figure:: ../../_static/img/certs-move-flexpendant.png
      :alt: Two FlexPendant File Explorer views: Cut selected on RobotDriver's certificate in
            OPCUAServerCerts/rejected, then the certificate listed in OPCUAServerCerts/trusted.
      :align: center
      :figclass: screenshot

   On a Virtual Controller, the folders are in ``...\internal\OPCUAServerCerts`` in its file system.

   The user needs the grants **System administration** and **Modify network security
   properties**.

3. Run your application again. The connection fails again, and RobotDriver saves the controller's
   certificate in ``rejected/``.
4. On the external computer, move that file to ``trusted/`` in RobotDriver's certificate store.
5. Run your application again. The connection succeeds.

.. important::

   Trust only certificates from known sources. Anyone who holds the private key of a trusted
   certificate can impersonate its owner.

.. tip::

   For more on managing the controller's certificates, see *Application manual - Embedded OPC UA
   Server* (:abbdoc:`3HAC085436-001`).
