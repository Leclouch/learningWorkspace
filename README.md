# Heroes Workspace

## Question

1. Apa itu ROS2?

- Robotic Operationg System 2, Software yang mempermudah mekanisme membuat robot 

2. Apa keunggulan ROS2?

- Open Source, Banyak komunitas

3. Jelaskan 3 metode komunikasi yang ada di ROS2!

- Action
Action Merupakan Node A memberi perintah ke node B secara berlanjut, tiap step Node B akan memberikan feedback juga. Action bisa berhenti di tengah jalan
- ServiceA
Node A request ke node B, pesan berisi request. kemudian dikirim ke Node B, Node B kemudian memberi Response sesuaiminta Node i apa yang d
- Topic
Diantara node teradapat topic yang dimana publisher meng publish pesan ke topic. Kemudian Topic akan di subscribe oleh subcriber

4. Apa itu workspace?
- Direktori yang mengandung ros2 packages, sehingga kita bisa menggunakan advantages dari ros2 tanpa 

5. Jelaskan program yang dibuat di Milestone di bawah.

- import tipe "Twist"
-  buat dulu class TurtleCmdVelPublisher() yang menginherit dari Node
- buat Node dengan nama "turtle_cmd_vel_publisher"
- suruh publish dengan tipe data twist, ke topic "/turle1/cmd_vel", jujur 10 aku gatau buat apa 
- bikin variabel timer perios 1 detik
- buat supaya tiap 1 detik, jalankan fungsi timer_callback dan ulangi terus
- output log

- msg = twist
- linear x kasih 2 dan angular z kasih 1
- publish msg yang telah diisi
- output log



## Milestone

Buatkan satu program publisher yang publish ke topic untuk menggerakkan Turtlesim dengan python. Tujuannya adalah untuk menggerakkan turtle bergerak lingkaran secara terus menerus.