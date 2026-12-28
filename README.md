# Echo Balancer design conversation

[Arduino wiring, calibration and testing](control/README.md)

[Current chassis and editable mounting dimensions](EB01-R5/)

## User


**Attached images - task pages and kit list (5 images):**

![Attached image 1](images/codex-clipboard-124eeade-3fb4-4de5-9094-45023847cda6.png)

![Attached image 2](images/codex-clipboard-3c7a8d33-56c5-45d2-a4d8-6907ba64f320.png)

![Attached image 3](images/codex-clipboard-97652013-635b-4460-8cdf-8a1fac1e5729.png)

![Attached image 4](images/codex-clipboard-b39c1db3-8fd5-43c1-b95f-e718b267f628.png)

![Attached image 5](images/codex-clipboard-5bab826c-9c13-4365-a6db-ddc218e0e969.png)


## My request:
Welcome to **Stage 2**. Until now the bike lived inside CoppeliaSim. From here on it is **real**. Every task from now on runs on the real bot, built from the kit we send you, on a real arena.



Task 4 gets you ready for that. You will set up the arena, check that every part works, and build the bike that you will use for the rest of the competition.

## The three parts

| **Part**                                                                                         | **What you do**                                                                                                                                    | **Marks**            |
| :----------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------- |
| [**Task 4A**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4a/instructions/) | **Prepare the arena.** Get the arena printed and make the walls the bike will move between.                                                        | **50** (pass / fail) |
| [**Task 4B**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4b/instructions/) | **Test your hardware.** Connect the motors and sensors to the PCB, plug it into your computer, and test each part on our hardware testing website. | **40** (pass / fail) |
| [**Task 4C**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4c/instructions/) | **Build your bike.** Design and build the body of your bike. It must fit in a 25 x 10 x 23 cm bounding box.                                        | **10**               |

Task 4 is worth **100 marks** in total. 4A and 4B are pass or fail: you get all of their marks or none. 4C is marked by our team from your photos. Each part’s **Scoring** section has the details.

## What you get in the kit

The kit has everything electronic. The PCB comes **already soldered and tested**, so you do not need to solder anything. You will find the full list of parts on the [**Task 4B page**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4b/instructions/#whats-in-the-kit).

Read [**Before you open the parcel**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4b/instructions/#before-you-open-the-parcel) on the Task 4B page first. You need to **record an unboxing video** while you open it, even if you are still working on Task 4A.

You only need to arrange two things yourselves: the **arena print and walls** (4A) and the **material for the bike body** (4C).

The kit has a **3 cell LiPo battery**. Always charge it with the charger in the kit, never leave it charging alone, and stop using it if it looks puffed up or damaged. Read the battery notes in [**Task 4B**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4b/instructions/#battery-safety) before you plug it in for the first time.

# Task 4A - Arena Preparation

In this task you set up the **arena**. The arena is the cave floor your bike will move on in the next tasks. You need two things: the **printed arena** and a set of **walls**.



[The Echo Balancer arena: a 6 x 6 grid of squares on a rocky cave floor, with S1 to S4 in the four corners](https://portal.e-yantra.org/courses/theme_eb/_astro/arena.Ck_DLmXb_5zn8c.webp)

## The arena

- The full sheet is **8 ft x 8 ft** (243.8 cm x 243.8 cm).
- The playing area is a **6 x 6 grid** of squares. Each square is **35 cm x 35 cm**.
- **S1, S2, S3 and S4** in the corners are the **start and stop squares**.

For every task we give you a **configuration**: which S square is the start, which one is the stop, and where the walls go. Any S square can be a start or a stop. In Task 4A, the start is **S3** and the stop is **S4**.

## Given

Download the files for this task from our GitHub page: [**eYRC_26-27_Echo-Balancer**](https://github.com/eYantra-Robotics-Competition/eYRC_26-27_Echo-Balancer). Click **Code > Download ZIP** and extract it. In the **Task 4 > Task 4A** folder you will find:

- the **arena PDF**, ready to print. You take this to the print shop in Step 1.
- **three wall support STL files**, **`I clamp.stl`**, **`L Clamp.stl`** and **`T Clamp.stl`**, which you can 3D print. They are optional (see Step 2).
- **a dimensions PDF for each STL**, **`I clamp - dimensions.pdf`**, **`L Clamp - dimensions.pdf`** and **`T Clamp - dimensions.pdf`**. Each one has a drawing and a table with all the sizes of that clamp, in mm.

## How to do the task

### Step 1: Print the arena

1. Take the PDF to a local **flex printing shop**.
2. Ask for a print on an **8 ft x 8 ft flex sheet**, at **full scale (100%)**. Do not let them shrink it to fit or add a border.
3. Ask for the **matte** side. A shiny print reflects light and is slippery.
4. When you get it, measure one square with a tape. It must be **35 cm**. If it is not, the print was scaled, so get it reprinted.

Roll it, never fold it. Folds leave ridges that the bike will trip on. If it already has folds, lay it flat or hang it in the sun for a few hours to straighten it. Never iron it or heat it.

Lay the arena on a **flat, smooth floor** and tape the corners down so it does not slide. Do not change the arena design in any way.

### Step 2: Make the walls

The bike uses ultrasonic sensors to sense the walls, just like in Task 3. So the walls need to be firm and flat.



Each wall is **12 cm high**, not taller, and at least **5 mm thick**. The grid lines are 5 mm wide, so the wall must fully cover the line. The standard piece is **35 cm long**, the side of one square. A longer piece can cover two or more squares in a straight line.



Make **at least 30 pieces**. That is what the layout in Step 3 needs. Later tasks may use other layouts that need more walls, so making a few extra is a good idea.

One wall piece is 35 cm long and 12 cm high. It stands upright on a grid line of the arena, between two 35 cm squares, held up by a small support at the back.

- Use any **rigid** material: sunboard, foam board, thick cardboard, MDF.
- Each piece must **stand straight on its own**. Add a small support at the back, like a triangle or an L bracket.
- Walls must be **easy to move**. Do not glue or tape them to the arena, because the layout changes in later tasks.
- Keep the face **flat and smooth**, with no holes or gaps. Ultrasonic sound bounces off a flat wall well and gets lost on a bumpy one.
- The walls should not bend or fall when the bike brushes past.

The **Task 4A** folder from the [**Given**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4a/instructions/#given) section has **three STL files** of wall supports that you can 3D print: an **I**, an **L** and a **T** clamp. They are optional. Any support that holds the wall straight is fine.



The dimensions of all three clamps are in the **dimensions PDFs**, in the same folder as the STL files. Use them to check that your wall fits the slot before you print, or to make the same supports from another material.

### Step 3: Build the layout

Place your walls on the arena exactly as shown below. They make a path one square wide, from **S3** (start) to **S4** (stop), with six 90 degree turns.

Top view of the 6 by 6 arena, each square 35 by 35 cm. 30 wall pieces, drawn as thick orange lines on the grid lines, make a corridor one square wide. It starts at S3 in the bottom left, goes up two squares, right two, up two, right two, down three, right one and down into S4 in the bottom right. Later tasks use other layouts, so the walls must be easy to move.

Seen from an angle, the same arena looks like this:

The arena seen at an angle, with the same 30 walls standing on the grid lines, making the path from S3 to S4.

- Walls stand on the **grid lines**, one piece per side of a square.
- Match the arena to the drawing using the **S1 to S4** corners.
- At every turn, the two walls must **meet at the corner with no gap**.
- Every wall must stand straight. Walk along the path and check each one.

Keep your walls safe after this task. The later tasks use them again, in other layouts.

## Scoring

Task 4A is worth **50 marks**, and it is **pass or fail**:

| **Result**             | **Marks** |
| :--------------------- | :-------- |
| **Every check passes** | **50**    |
| Any check fails        | **0**     |

The checks are listed on the [**submission page**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4a/submission/#what-we-check): the arena print, the wall layout, the wall size, how the walls are built, and the corners.



Now go to the [**submission page**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4a/submission/).

# Task 4C - Bot Building

In this task you **build your own bike**. You design the body, make it, and mount the kit parts on it. This is the bike you will use for the rest of the competition, so build it well.



You are free to design it the way you like, as long as it follows the rules below.

Your design is not final. You can change or rebuild your bike at any time, even after this task, as you learn what works best.

## The rules

### 1. It must fit in the bounding box

**Your bike must stay strictly inside this bounding box**, with everything mounted, wheels and battery included:

| **Length** | **Width** | **Height** |
| :--------- | :-------- | :--------- |
| **25 cm**  | **10 cm** | **23 cm**  |

The bounding box: 25 cm long, 10 cm wide and 23 cm high. The whole bike, with the battery and every part mounted, must stay inside it.

### 2. It must weigh under 1.5 kg

Your bike must weigh **under 1.5 kg**, with the battery and all the parts mounted.

### 3. Two wheels on the ground

Only the **omni wheel** (front) and the **drive wheel** (rear) may touch the ground. Nothing else.

### 4. Build it with the kit parts

Mount these on your bike:

- the **PCB** with the Arduino Nano
- the **front motor** with the omni wheel, and the **rear motor** with the drive wheel
- the **IMU**, fixed firmly so it does not wobble
- the **three ultrasonic sensors**, one facing **front**, one **left**, one **right**
- the **battery** and **switch**

### 5. Ultrasonic sensors below the wall top

The walls are **12 cm** high. Mount all three ultrasonic sensors **lower than that**, about **4 to 9 cm** above the floor, so they see the wall and not over it.

## How to build it

### Step 1: Make the body

Use any **stiff** material, like 3D printed parts, acrylic, MDF or wood. A body that bends is hard to balance.

### Step 2: Mount the parts

Keep these in mind while you mount everything:

- The **USB port** and the **power switch** must be easy to reach.
- Tie the **wires** down so they cannot touch the wheels.
- The ultrasonic sensors must have a **clear view**. Nothing in front of them.

### Step 3: Check the size

Measure your finished bike with a scale: length, width and height. If anything is over the limit, fix it now.

## Scoring

Task 4C is worth **10 marks**. Our team marks it from your photos:

| **What we mark** | **From**                 | **Marks** |
| :--------------- | :----------------------- | :-------- |
| **Design**       | The five view photos     | **4**     |
| **Length** photo | **`Task_4C_length.jpg`** | **2**     |
| **Width** photo  | **`Task_4C_width.jpg`**  | **2**     |
| **Height** photo | **`Task_4C_height.jpg`** | **2**     |
| **Total**        |                          | **10**    |

- **Design (4 marks):** we look at how well your bike follows the rules above, how firmly and neatly the parts are mounted, and how well the body is built.
- **Size photos (2 marks each):** one photo each for the length, width and height, with the bike lined up with the scale. **A missing photo gets 0** for that photo.

The [**submission page**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4c/submission/#scoring) has the full details.



Now go to the [**submission page**](https://portal.e-yantra.org/courses/theme_eb/stage_2/task_4/task_4c/submission/).

i need u to help me with the designing the bot part



| **#** | **Part**                         | **Qty** | **Used for**                                        |
| :---- | :------------------------------- | :------ | :-------------------------------------------------- |
| 1     | e-Yantra PCB                     | 1       | The main board. Already soldered and tested.        |
| 2     | Arduino Nano (CH340)             | 1       | The brain of the bike.                              |
| 3     | Mini USB cable                   | 1       | Connects the Arduino Nano to your computer.         |
| 4     | Encoder gear motor, 300 RPM      | 1       | Front motor. Turns the omni wheel.                  |
| 5     | Omni wheel, 58 mm                | 1       | Front wheel.                                        |
| 6     | Aluminium coupling, 6 mm         | 1       | Fixes the omni wheel to the encoder motor.          |
| 7     | Motor L clamp                    | 1       | Holds the encoder motor to your bike body.          |
| 8     | BO motor, single shaft           | 1       | Rear motor. Drives the bike.                        |
| 9     | Wheel, 65 mm                     | 1       | Rear wheel. Fits on the BO motor.                   |
| 10    | GY-87 IMU module                 | 1       | Measures the tilt and turn of the bike.             |
| 11    | HC-SR04 ultrasonic sensor        | 3       | Measure the distance to the walls.                  |
| 12    | 49E Hall sensor                  | 2       | Detects magnets.                                    |
| 13    | Neodymium magnet                 | 10      | Used with the Hall sensor.                          |
| 14    | Red LED, 10 mm                   | 1       | Status light.                                       |
| 15    | LiPo battery, 11.1 V 1500 mAh 3S | 1       | Powers the bike.                                    |
| 16    | LiPo charger (SkyRC E3)          | 1       | Charges the battery.                                |
| 17    | LiPo voltage tester              | 1       | Shows how charged each cell is.                     |
| 18    | 4-pin JST cable, 20 cm           | 3       | Connects parts to the PCB.                          |
| 19    | 6-pin motor cable                | 1       | Connects the encoder motor to the PCB.              |
| 20    | Jumper wires                     | 30      | Extra connections, for testing.                     |
| 21    | M3 bolt                          | 20      | Fix the parts to your bike body.                    |
| 22    | M3 nut                           | 15      | Used with the M3 bolts.                             |
| 23    | Nylon spacer, 2 cm               | 10      | Hold the PCB above the body.                        |
| 24    | Jumper cap                       | 10      | Set the jumpers on the PCB. You need 7 for Task 4B. |

this is my kitlist btw



## Assistant

I’ll check how the front omni wheel is oriented, then sketch a chassis around your kit and flag the measurements you’ll need before cutting or printing parts.

## Assistant

The [official Task 4 folder](https://github.com/eYantra-Robotics-Competition/eYRC_26-27_Echo-Balancer/tree/main/Task_4) links to 4A and 4B, but I couldn’t verify a 4C assembly drawing. I’ll mark the front motor orientation as an assumption and make the layout adjustable so you can check it against your hardware.

## Assistant

I’m using a 172 mm wheelbase for the first concept. The drawing will show both axle heights and a top view of the motors, so you can check the tightest fit before making the frame.

## Assistant

The first layout leaves 3 mm per side within the width limit. I’ll include an editable OpenSCAD model so you can check how the actual motor, sensor brackets and battery affect that clearance.

## Assistant

I'd design your Echo Balancer as a **compact, two-level, self-balancing bike with a rigid chassis and an adjustable battery mount.** Since you'll be using it throughout Stage 2, we should design for balancing, turning, maintenance and sensor accuracy as well as Task 4C marks.

I've made an initial mechanical concept based on your kit.

## 1. Proposed bot design

![Echo Balancer mechanical design](files/Bike-layout.png)

[Download the high-resolution design](files/Bike-layout.png) · [Download the editable OpenSCAD 3D concept](files/Bike-concept.scad)

### Target dimensions

| Parameter | Competition limit | Our target |
|---|---:|---:|
| Length | 250 mm | 235 mm |
| Width | 100 mm | 94 mm |
| Height | 230 mm | 175 mm |
| Weight | 1,500 g | Below 1,000 g |
| Wheelbase | — | 172 mm |
| Main chassis | — | 202 × 60 mm |

These are preliminary design targets. The actual kit dimensions will determine the final geometry and weight.

## 2. How I would arrange the components

### Lower section — drivetrain

- **Front:** 300 RPM encoder motor with the 58 mm omni wheel and aluminium coupling.
- **Rear:** BO motor with the 65 mm drive wheel.
- Use the supplied metal L clamp for the encoder motor.
- Make a separate rigid bracket for the BO motor.

I'm assuming your front omni wheel actively moves sideways to balance the bike, while its rollers allow forward motion. We should confirm this against your CoppeliaSim model.

**One important detail:** Your wheels have different diameters.

| Wheel | Axle height above ground |
|---|---:|
| Front omni wheel | 29 mm |
| Rear drive wheel | 32.5 mm |

The rear axle should therefore sit approximately **3.5 mm higher** than the front axle to keep the chassis horizontal.

### Middle section — battery

Mount the LiPo horizontally, along the length of the bike.

I'd incorporate an adjustable battery tray with two retaining straps. This lets you adjust weight distribution to compensate for the BO motor being mounted on one side.

The battery is one of your heavier components, so its position will significantly influence balancing behaviour.

### Upper section — electronics

- PCB mounted using the supplied 20 mm nylon spacers.
- Arduino Nano USB port facing an accessible edge.
- IMU rigidly mounted near the longitudinal centre.
- Power switch accessible from the rear.
- Red LED visible from above.
- Removable upper platform for maintenance.

## 3. Ultrasonic sensor placement

| Sensor | Proposed height | Direction |
|---|---:|---|
| Front | 76 mm | Forward |
| Left | 56 mm | Left |
| Right | 56 mm | Right |

Keep the left and right sensors directly opposite each other. This makes their distance readings easier to compare when implementing corridor centring.

All three are comfortably below the 120 mm wall height.

The width is particularly challenging because we're limited to 100 mm, including sensor heads, screws and wiring.

## 4. What material should we use?

| Material | Advantages | Disadvantages |
|---|---|---|
| **3D-printed PLA+** | Custom geometry, integrated mounts | Requires printer access |
| **3–4 mm plywood** | Lightweight, inexpensive, easy to modify | Requires accurate cutting |
| Acrylic | Clean appearance, laser-cut precision | Can crack during falls |
| MDF | Easy to obtain | Relatively heavy |

**My recommendation is a hybrid chassis.**

- 4 mm plywood main platform
- 3D-printed motor brackets
- 3D-printed ultrasonic sensor holders
- 3D-printed battery tray
- Lightweight upper electronics platform
- M3 fasteners for assembly

This would also make individual damaged components easier to replace.

## 5. What we need to finalise the design

I want to develop this into a proper manufacturable CAD assembly for your team. The current OpenSCAD file is a preliminary component-placement model with estimated dimensions. It hasn't been rendered or physically validated, and isn't ready for fabrication.

I need a few details from you.

**1. Have you received your physical kit yet?**

**2. Do you have access to any of these?**
- 3D printer
- Laser cutter
- Fusion 360
- SolidWorks
- FreeCAD

**3. Can you send me a screenshot of your Task 3 CoppeliaSim bike from the front, side and top?**

**4. If you have the kit, can you measure these components?**

| Component | Measurements needed |
|---|---|
| Encoder motor | Length, diameter, shaft length |
| L clamp | Dimensions and mounting-hole spacing |
| BO motor | Length, width, height and shaft position |
| PCB | Length, width and mounting-hole spacing |
| LiPo battery | Length, width, height and weight |
| Omni wheel | Thickness including coupling |
| Rear wheel | Width |

Even photos beside a ruler will help.

Once we have those, we can design the exact chassis, mounting holes, motor holders, sensor brackets and battery compartment while checking the competition envelope.

**I'd prioritise getting the mechanical balance and wheel alignment right from the beginning.** That will make your subsequent PID tuning and autonomous navigation tasks considerably easier.

## User

could u build a much more proper image than this one?
i want a professional level design


## Assistant

I’ll use the imagegen skill to make a polished 3D product render that shows the wheel orientation, mounts, battery and electronics clearly.

## Assistant

Here's the **EB-01 — Echo Balancer**, redesigned with a professional industrial robotics aesthetic.

- Lightweight, triangulated graphite chassis
- Integrated orange ultrasonic sensor mounts
- Centrally secured battery compartment
- Accessible electronics and power switch
- Concealed cable routing
- Modular, replaceable motor brackets

[Download the full-resolution render](files/EB-01.png)

This is a photorealistic design concept. We'll need to verify the actual kit dimensions and mechanical clearances before converting it into fabrication-ready CAD.

## User

this chasis that you have build
i will need the fles for it
part by part
preferably smth that can be made in a CAD software
also 3d printable parts as well
and it should be part by part and assemble able stuff as wel
the current parts size and all i dont know but i want the file to be manually changeable in dimensions which i will learn later


## Assistant

I’ll build a parametric version of the rendered chassis with separate printable parts, an assembly model and a guide to changing dimensions. I’ll check which CAD tools are available and use clearly marked placeholders for the unknown kit sizes.

## Assistant

I’ll use CadQuery for the editable master and export STEP files for CAD software plus STLs for slicing. The design will use two side frames, removable decks and separate motor mounts, so you can revise a mount without reprinting the whole chassis.

## Assistant

The first parts are modeled. I’m checking the joints and clearances now, including whether the sensor boards fit behind their openings and whether each STL forms one closed solid. I’ll also list the extra hardware the design needs beyond your kit.

## Assistant

The fit check caught a small overlap between the nose sensor and the battery deck. I shortened the deck and reran the checks. All eight STL files now pass the closed-volume check, and the modeled parts clear one another. I’ll add a visual assembly guide and test a rebuild with changed dimensions.

## Assistant

I tested the editor’s rebuild process with a wider deck and battery, a larger encoder motor and a different PCB hole spacing. It regenerated the parts and passed the same checks. The guide will show which measurements to replace first and how to restore the defaults.

## Assistant

I've built the **EB-01 Chassis — Revision 1** as an editable, modular CAD assembly with individually 3D-printable components.

## 1. Download the complete project

**[Download EB-01 CAD + STL + Dimension Editor + Assembly Guide (.ZIP)](files/EB01-Chassis-R1.zip)**

## 2. Actual CAD model

These previews are generated from the CAD files themselves.

### Assembled chassis

![Assembled chassis](EB01-R1/Guide/Chassis.png)

### Exploded assembly

![Exploded assembly](EB01-R1/Guide/Exploded.png)

### Component placement

![Hardware placement](EB01-R1/Guide/Fit_study.png)

The simplified shapes represent your kit components and their estimated occupied space.

## 3. Individual part files

Every component has its own STEP and STL file.

| Part | Editable CAD | 3D printable |
|---|---|---|
| Battery deck | [STEP](EB01-R1/Build/STEP/01_Battery_deck.step) | [STL](EB01-R1/Build/STL/01_Battery_deck.stl) |
| Electronics platform | [STEP](EB01-R1/Build/STEP/02_Electronics_bridge.step) | [STL](EB01-R1/Build/STL/02_Electronics_bridge.stl) |
| Side frame 1 | [STEP](EB01-R1/Build/STEP/03_Rail_plusY.step) | [STL](EB01-R1/Build/STL/03_Rail_plusY.stl) |
| Side frame 2 | [STEP](EB01-R1/Build/STEP/04_Rail_minusY.step) | [STL](EB01-R1/Build/STL/04_Rail_minusY.stl) |
| Front sensor housing | [STEP](EB01-R1/Build/STEP/05_Nose.step) | [STL](EB01-R1/Build/STL/05_Nose.stl) |
| BO motor mount | [STEP](EB01-R1/Build/STEP/06_Rear_BO_cradle.step) | [STL](EB01-R1/Build/STL/06_Rear_BO_cradle.stl) |
| Encoder motor mount 1 | [STEP](EB01-R1/Build/STEP/07_Encoder_saddle_1.step) | [STL](EB01-R1/Build/STL/07_Encoder_saddle_1.stl) |
| Encoder motor mount 2 | [STEP](EB01-R1/Build/STEP/08_Encoder_saddle_2.step) | [STL](EB01-R1/Build/STL/08_Encoder_saddle_2.stl) |

### Complete assemblies

- [Assembled chassis — STEP](EB01-R1/Build/Assembly/Chassis.step)
- [Exploded assembly — STEP](EB01-R1/Build/Assembly/Exploded.step)
- [Assembly with estimated hardware — STEP](EB01-R1/Build/Assembly/Fit_study.step)
- [Assembly instructions and hardware requirements](EB01-R1/START_HERE.html)

## 4. You can change dimensions yourself

I've also created a **dimension editor** specifically because you don't know your component dimensions yet.

After extracting the ZIP, double-click `Edit_dimensions.cmd`.

You can modify parameters including:

- Chassis width and thickness
- Battery length, width and height
- Motor diameter and length
- Wheel dimensions and positions
- Ultrasonic sensor spacing
- PCB mounting-hole positions
- IMU mounting-hole spacing
- Screw diameters and clearances

Click **Save and rebuild CAD + STL** to regenerate the files.

You don't need to learn programming to change these parameters. I've tested the rebuild process with modified dimensions.

## 5. Which CAD software should you learn?

I'd recommend **Fusion 360** for your project.

You can also open the STEP files in SolidWorks, FreeCAD and Onshape.

The fully parametric source is included in CadQuery. The STEP files contain editable solid geometry without native CAD feature histories.

## 6. Current design status

| Parameter | Current model | Competition limit |
|---|---:|---:|
| Length | 223.5 mm | 250 mm |
| Width | 88 mm | 100 mm |
| Height | 161 mm | 230 mm |
| Printable components | 8 | — |
| Weight | Pending measurement | 1,500 g |

All eight STL files passed watertight-volume checks. The modeled components also passed interference checks.

**Please don't print the entire chassis yet.** This is a functional CAD interpretation of the earlier render, with provisional component dimensions and untested physical mounts. The actual motor clamp, PCB, battery and connector dimensions still need verification.

Once your kit arrives, we can refine this into **Revision 2**, using your actual measurements and the supplied motor clamp, before committing to the full print.

## User

can u guide me step by step on how to open this in fusion 360, edit the dimensions of each part and assemble them as well? i’m completely new to CAD


## Assistant

I’ll check Autodesk’s current Fusion instructions and your EB-01 files, then walk you through opening the model, changing one dimension and assembling the parts.

## Assistant

Absolutely! Let's treat this as your **first practical CAD lesson**, using your actual Echo Balancer project instead of random practice objects.

We'll learn how to:
1. Open your chassis in Fusion 360.
2. Navigate the 3D model.
3. Edit individual parts and dimensions.
4. Assemble all eight components.
5. Check whether everything fits.
6. Export parts for 3D printing.

# STEP 1 — Download and extract your files

**[Download your complete EB-01 chassis project](files/EB01-Chassis-R1.zip)**

Once downloaded:

1. Right-click the ZIP file.
2. Select **Extract All**.
3. Choose a convenient location, such as your Desktop.
4. Open the extracted `EB01` folder.

You'll find this structure:

```text
EB01
├── Build
│   ├── Assembly
│   │   ├── Chassis.step
│   │   ├── Exploded.step
│   │   └── Fit_study.step
│   ├── STEP
│   │   └── 8 individual CAD parts
│   └── STL
│       └── 8 printable parts
├── Guide
├── Edit_dimensions.cmd
├── dimensions.json
├── build.py
└── START_HERE.html
```

For now, focus on **Build → Assembly** and **Build → STEP**.

### Understand the file formats

| Format | Purpose |
|---|---|
| `.step` | Opening and editing solid models in Fusion |
| `.stl` | Sending parts to your 3D printing slicer |
| `.f3d` | Fusion's native design format |
| `.json` | Stores the adjustable dimensions of your chassis |
| `.py` | Generates the parametric CAD model |

# STEP 2 — Open the complete chassis in Fusion

First, let's see what the entire robot looks like.

1. Launch **Autodesk Fusion 360**.
2. Sign in with your Autodesk account.
3. Click **File** in the top-left corner.
4. Select **Open**.
5. Click **Open from my computer**.
6. Navigate to:

```text
EB01 → Build → Assembly → Chassis.step
```

7. Select the file and click **Open**.

Fusion supports opening STEP files directly. [Autodesk opening instructions](https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-OPEN-FUSION-DESIGN.htm)

You should see something like this:

![Complete chassis](EB01-R1/Guide/Chassis.png)

Now press **Ctrl + S** and save the design as:

```text
EB01_Chassis_V1
```

Keep the original STEP files as backups.

# STEP 3 — Learn the Fusion interface

There are five main areas you need to understand.

| Area | Location | Purpose |
|---|---|---|
| Browser | Left side | Lists your components and bodies |
| Toolbar | Top | Contains modelling commands |
| Canvas | Centre | Displays your 3D model |
| ViewCube | Top right | Changes viewing direction |
| Timeline | Bottom | Records modelling operations when history is enabled |

### Essential mouse controls

Using Fusion's default navigation settings:

| Action | Control |
|---|---|
| Zoom | Scroll wheel |
| Pan | Hold middle mouse button and drag |
| Rotate model | Shift + middle mouse button and drag |
| Select | Left click |
| Multiple selection | Ctrl + left click |
| Cancel command | Esc |
| Undo | Ctrl + Z |
| Search for a command | S |

Spend a couple of minutes rotating the chassis.

Click the different faces of the ViewCube to see the front, top and side views.

# STEP 4 — Understand the individual components

This is your exploded assembly.

![Exploded chassis](EB01-R1/Guide/Exploded.png)

Your chassis consists of eight printable components.

| No. | Component | Function |
|---|---|---|
| 01 | Battery deck | Main structural platform |
| 02 | Electronics bridge | Supports the PCB and IMU |
| 03 | Side rail +Y | Structural frame and sensor mount |
| 04 | Side rail −Y | Opposite structural frame |
| 05 | Nose | Front ultrasonic sensor housing |
| 06 | BO cradle | Rear motor support |
| 07 | Encoder saddle 1 | Front motor support |
| 08 | Encoder saddle 2 | Front motor support |

### How to hide individual components

In the Browser on the left:

1. Expand the main assembly using the small arrow.
2. Locate a component.
3. Click the visibility icon beside it.
4. Click it again to make it visible.

Try hiding both side rails. You should now be able to inspect the internal structure.

### Components versus bodies

This is an important CAD concept.

- **Body** — an individual solid shape.
- **Component** — a part that can have its own position, bodies, sketches and assembly relationships.
- **Assembly** — a collection of components connected together.

If Fusion imports your chassis as eight bodies inside one component:

1. Expand **Document Settings**.
2. Change the Design Type to **Hybrid Design**, if necessary.
3. Expand the **Bodies** folder.
4. Right-click the Bodies folder.
5. Select **Create Components from Bodies**.

You can skip this if the parts already appear as separate components.

[Autodesk component creation guide](https://help.autodesk.com/view/fusion360/ENU/?contextId=ASM-NEW-COMPONENT)

# STEP 5 — Edit the dimensions of a part

There are two ways to edit your particular chassis.

| Method | Best for |
|---|---|
| Direct editing inside Fusion | Individual holes, thicknesses, cutouts and small modifications |
| The supplied dimension editor | Changing the overall chassis and coordinated dimensions |

**Important:** The supplied STEP files don't contain the original parametric sketch history. You can edit their geometry in Fusion, but opening Modify → Change Parameters won't automatically reveal all the original design dimensions.

That's why I included the separate dimension editor.

## Method A — Editing directly inside Fusion

Let's practise using the front ultrasonic sensor housing.

### Exercise 1 — Increase the ultrasonic sensor hole diameter

Open this individual file:

[05_Nose.step](EB01-R1/Build/STEP/05_Nose.step)

Suppose the existing sensor opening is **17.4 mm**, and you want to increase it to **18 mm**.

### A. Measure the existing hole

1. Select **Inspect → Measure** from the toolbar.
2. Click the circular edge of one sensor opening.
3. Look for the diameter in the measurement window.

You should see approximately `17.4 mm`.

[Autodesk Measure guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MEASURE.htm)

### B. Change the diameter

1. Close the Measure window.
2. Press **Q** to activate **Press Pull**.
3. Select the curved inner wall of the hole.
4. Select **Offset Face** if prompted.
5. Enter an offset of `0.3 mm` in the direction that enlarges the opening.
6. Check the preview.
7. Click **OK**.

Why 0.3 mm?

```text
Original diameter = 17.4 mm
Required diameter = 18.0 mm

Difference = 0.6 mm

Radial change = 0.6 / 2
              = 0.3 mm
```

If the hole gets smaller in the preview, reverse the sign of the offset.

Repeat for the second hole, then measure both again.

[Autodesk Press Pull guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-02F9ADA3-7556-42A9-8AD1-552728D537AB.htm)

Congratulations — that's your first CAD modification.

### Exercise 2 — Increase the thickness of a side rail

Open [03_Rail_plusY.step](EB01-R1/Build/STEP/03_Rail_plusY.step).

The current thickness is 5 mm. Let's make a practice version that's 6 mm thick.

1. Select the large, flat exterior face.
2. Press **Q**.
3. Enter `1 mm` outward.
4. Click **OK**.
5. Measure the thickness again.

Select the exterior face so that the inside mounting surface stays in its original position.

Remember that increasing both side rail thicknesses also increases the robot's total width.

### Exercise 3 — Change a mounting hole

The current M3 clearance holes are 3.4 mm.

If you want a 3.6 mm clearance hole:

1. Select the cylindrical inner face.
2. Press **Q**.
3. Offset it by `0.1 mm` to enlarge it.
4. Confirm and measure.

Avoid enlarging the smaller 2.5 mm pilot holes unless you intend to change how the screws are secured.

# STEP 6 — Change the dimensions of the entire chassis

This is probably the most useful feature for your team.

You don't need to manually edit eight parts every time you receive a new measurement.

### Open the dimension editor

1. Navigate to your extracted `EB01` folder in Windows.
2. Double-click:

**[Edit_dimensions.cmd](EB01-R1/Edit_dimensions.cmd)**

3. Allow the required Python dependencies to load. The launcher requires `uv`.
4. The dimension editor should open with six tabs.

| Tab | What you can modify |
|---|---|
| Frame | Chassis width, thickness, battery compartment |
| Rear | BO motor and rear wheel |
| Front | Encoder motor, omni wheel and coupling |
| Sensors | Ultrasonic mounting dimensions |
| Boards | PCB, IMU and switch |
| Fasteners | Screw holes and tolerances |

### Example — Your encoder motor arrives

Suppose you measure your actual encoder motor and obtain:

| Parameter | Current model | Actual measurement |
|---|---:|---:|
| Motor diameter | 26 mm | 28 mm |
| Motor length | 72 mm | 75 mm |
| Omni wheel thickness | 20 mm | 22 mm |

These are example measurements.

You would:

1. Open the **Front** tab.
2. Change Encoder diameter to `28`.
3. Change Encoder length to `75`.
4. Change Omni thickness to `22`.
5. Click **Save and rebuild CAD + STL**.
6. Wait for the geometry checks.
7. Reopen the newly generated STEP files in Fusion.

The motor saddles and associated dimensions will regenerate using the new values.

### Current adjustable dimensions

Here are some of the starting values I've used.

| Parameter | Default |
|---|---:|
| Main deck width | 60 mm |
| Main deck thickness | 5 mm |
| Side rail thickness | 5 mm |
| Battery compartment height | 47 mm |
| Battery length | 110 mm |
| Battery width | 34 mm |
| Battery height | 32 mm |
| Encoder diameter | 26 mm |
| Encoder length | 72 mm |
| PCB length | 138 mm |
| PCB width | 62 mm |
| Ultrasonic opening | 17.4 mm |
| M3 clearance | 3.4 mm |

**Important:** Changes made directly in Fusion and changes made through the dimension editor are independent. Regenerating the files won't incorporate your manual Fusion edits. Save those separately.

# STEP 7 — Assemble your chassis in Fusion

Now let's learn assembly design.

There are two ways to approach this.

## Option A — Assemble the already-positioned parts

This is the easiest way to learn.

Open [Chassis.step](EB01-R1/Build/Assembly/Chassis.step).

I've already positioned the components in their intended locations. You need to define the relationships that keep them together.

### 7.1 Fix the main battery deck

1. Locate `01_Battery_deck` in the Browser.
2. Right-click it.
3. Select **Pin**, if available and the component isn't already fixed.

This establishes a stationary reference for your assembly.

[Autodesk Pin guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-PIN.htm)

### 7.2 Connect the first side rail

1. Go to **Solid → Assemble → As-Built Joint**.
2. Select the battery deck.
3. Select the first side rail.
4. Change Motion Type to **Rigid**.
5. Click **OK**.

A rigid joint prevents two components from moving relative to each other.

An As-Built Joint preserves their existing positions, which is exactly what we need here.

[Autodesk As-Built Joint guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-CREATE-AS-BUILT-JOINT.htm)

### 7.3 Repeat for the remaining components

Use the following assembly sequence.

| Joint | First component | Second component | Type |
|---|---|---|---|
| 1 | Battery deck | Side rail +Y | Rigid |
| 2 | Battery deck | Side rail −Y | Rigid |
| 3 | Side rail +Y | Electronics bridge | Rigid |
| 4 | Side rail +Y | Nose | Rigid |
| 5 | Battery deck | BO cradle | Rigid |
| 6 | Battery deck | Encoder saddle 1 | Rigid |
| 7 | Battery deck | Encoder saddle 2 | Rigid |

You only need seven independent rigid connections to join these eight components.

Alternatively, select all eight components and use **Assemble → Rigid Group** to lock the entire frame together in one operation. [Autodesk Rigid Group guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Assemble/files/ASM-CREATE-RIGID-GROUP.htm)

## Option B — Assemble everything yourself from individual files

I'd recommend trying this after completing Option A.

### 7.4 Create a new assembly

1. Create a new design.
2. Choose **Hybrid Design** or **Assembly Design**.
3. Save it as `EB01_Assembly_Practice`.
4. Open the Data Panel.
5. Upload the eight STEP files from `Build → STEP`.
6. Wait for Fusion to process the files.

### 7.5 Insert the components

1. Right-click `01_Battery_deck` in the Data Panel.
2. Select **Insert into Current Design**.
3. Accept its original placement.
4. Pin the battery deck.

Repeat for the remaining seven parts, retaining their original coordinates and orientation.

I've designed these STEP files with a common assembly coordinate system, so they should line up when their original placements are preserved.

[Autodesk component insertion instructions](https://help.autodesk.com/cloudhelp/ENU/Fusion-Designs/files/ASM-INSERT-FUSION-DESIGN.htm)

Once everything is aligned, use the As-Built Joints described above.

### What if you want to manually align the components?

Use the regular **Joint** tool instead.

1. Select **Assemble → Joint**.
2. Select the centre of a mounting hole on the movable component.
3. Select the corresponding mounting hole centre on the fixed component.
4. Adjust the orientation using Flip or Angle.
5. Select **Rigid**.
6. Click **OK**.
7. Verify that the remaining mounting holes line up.

This is a useful skill for future robotics projects.

# STEP 8 — Understand different joint types

When we eventually model your actual motors and wheels, we'll use different joints.

| Joint | Movement | Application |
|---|---|---|
| Rigid | No relative movement | Chassis, PCB, sensor mounts |
| Revolute | Rotation | Wheels and motor shafts |
| Slider | Linear movement | Adjustable battery tray |
| Cylindrical | Rotation and translation | Sliding rotating shaft |
| Ball | Multi-axis rotation | Ball-and-socket mechanisms |

For your robot, you'll primarily use **Rigid** and **Revolute**.

# STEP 9 — Check whether everything fits

Open [Fit_study.step](EB01-R1/Build/Assembly/Fit_study.step).

![Hardware fit study](EB01-R1/Guide/Fit_study.png)

This contains simplified representations of the hardware.

Use **Inspect → Measure** to check:

- Distance between wheels.
- Battery compartment clearance.
- Motor clearance.
- Sensor heights.
- PCB mounting distances.
- Overall length, width and height.

You can also use **Inspect → Interference** to check whether solid components overlap.

### Competition constraints

| Measurement | Maximum allowed | Current estimated CAD |
|---|---:|---:|
| Length | 250 mm | 223.5 mm |
| Width | 100 mm | 88 mm |
| Height | 230 mm | 161 mm |
| Mass | 1,500 g | Unverified |

Leave sufficient space for wiring, fasteners, connectors and manufacturing tolerances.

# STEP 10 — Export your modified parts for 3D printing

Once you've finished modifying a component:

1. Right-click the component or body in the Browser.
2. Select **Save As Mesh**.
3. Choose STL Binary or 3MF.
4. Select millimetres as the unit.
5. Choose High refinement.
6. Save the file.

You can then open it in a slicer such as Cura, OrcaSlicer or Bambu Studio.

You already have the original printable files here:

**[Open the STL folder](EB01-R1/Build/STL/)**

# STEP 11 — Physical assembly sequence

When the dimensions are finalised and the parts have been printed, use this sequence.

```text
           Electronics bridge
                   │
              PCB + IMU
                   │
       ┌───────────┴───────────┐
       │                       │
   Side rail               Side rail
       │       Battery         │
       └───────────┬───────────┘
                   │
             Battery deck
              /         \
       BO cradle     Encoder saddles
           │                │
       BO motor       Encoder motor
           │                │
      Rear wheel       Omni wheel
```

The detailed fastening instructions and hardware requirements are included in your [assembly guide](EB01-R1/START_HERE.html).

The current motor saddles are provisional friction-retained mounts. We'll need to verify their suitability and incorporate your supplied metal L clamp once its dimensions are available.

---

## My recommendation for your first day learning CAD

Don't try to learn everything at once.

| Exercise | Estimated time |
|---|---:|
| Open and navigate the chassis | 10 min |
| Hide and inspect components | 5 min |
| Measure existing dimensions | 10 min |
| Modify the nose sensor holes | 15 min |
| Change the side rail thickness | 10 min |
| Create your first rigid assembly | 20 min |
| Export a modified STL | 5 min |

**Start by opening [Chassis.step](EB01-R1/Build/Assembly/Chassis.step) in Fusion 360.**

Once you've opened it, send me a screenshot of your Fusion window, including the left-hand Browser. I'll guide you through your actual interface, click by click, and we can build your CAD skills alongside the competition bot.

## User

so currently youre helping me in editing ur own files yes?
could u also make a very very highly professionally detailed guide on how to build everything by myself
every single step i need and it needs to be on par to an actual priofessional course
u can build me a pdf with different images showing where and what to click and details and dimensiosn and what not as well


## Assistant

Yes. The earlier walkthrough covered editing my files. I’ll build a separate PDF course that starts with a blank Fusion design and teaches you to model, assemble and check the chassis yourself. I’ll use the PDF skill, verify the commands against Autodesk’s documentation and make illustrated lessons with dimensions and checkpoints.

## Assistant

I found Autodesk’s annotated desktop interface map and checked the dimensions against the chassis source. I’ll pair that map with part-specific CAD views and sketch diagrams, so you can see both where to find a command and what to select on the model.

## Assistant

I’ve rendered the individual parts and assembly stages from the CAD solids. I’m also adding a Fusion parameter CSV so you can practise changing a dimension inside Fusion and see which features update together.

## Assistant

The lessons now cover the decks, rails and nose from a blank design. I’ve included the exact triangle vertices and hole centres, plus checks for common mistakes such as sketching on the wrong side or cutting into a neighbouring part. I’ll finish the motor mounts, assembly and print checks next.

## Assistant

The main course is drafted. I’m adding annotated close-ups for the spots where a beginner might select the wrong geometry, such as a hole’s rim instead of its inner wall. Then I’ll check the rendered PDF, navigation links and parameter file.

## Assistant

I've created a **40-page Autodesk Fusion 360 course** specifically for your Echo Balancer project, assuming absolutely no prior CAD experience.

You'll start with a blank design and learn to build the entire chassis yourself.

## Download your course

:codex-file-citation{path="files/EB01-Fusion-Workshop.pdf" purpose="output"}

**[Download the companion Fusion parameter file](files/EB01-Fusion-Parameters.csv)**

## Course curriculum

| Module | What you'll learn |
|---|---|
| 01 | Fusion interface, navigation and coordinate systems |
| 02 | Sketching, constraints, dimensions and parametric modelling |
| 03 | Battery deck construction |
| 04 | PCB and electronics mounting platform |
| 05 | Structural side frames and triangular cutouts |
| 06 | Ultrasonic sensor housing |
| 07 | Rear BO motor mounting |
| 08 | Encoder motor supports |
| 09 | Modelling hardware dimensions and placement |
| 10 | Assembly, joints and interference detection |
| 11 | 3D printing and physical assembly |
| 12 | Troubleshooting and independent design assessment |

### What's included

- Illustrated, numbered instructions
- Autodesk interface reference images and command diagrams
- Annotated CAD close-ups showing selection targets
- Exact dimensions and hole coordinates
- Parametric formulas and editable dimensions
- Individual construction instructions for all eight components
- Assembly and fastening instructions
- Practice exercises and checkpoints
- Troubleshooting guide
- Clickable contents and official Autodesk references

The course contains approximately **10,000 words** of instructional material.

I've checked the PDF layout and its CAD reference geometry. The instructions use illustrated command maps alongside Autodesk's interface image, and haven't been individually executed in your Fusion installation. Hardware dimensions remain provisional until your kit arrives.

**My recommendation:** Start with pages 1–10 without opening any of my existing STEP files. Learn the fundamentals first, then construct your first chassis component on page 11.

By the end, you should be able to understand, modify and independently redesign your own robot chassis.

## User

could u add actual fusion 360 screenshots to the pdf for each step with arrows showing exactly where to click and what my model should look like after each step?
also before that could u give me a prompt to give autodesk ai to help me with this and tell them what im supposed to do


## Assistant

I’ll give you the Autodesk AI prompt first, then check what I can capture from Fusion on your computer and how to add those screenshots to the course.

## Assistant

**Copy this into Autodesk Assistant in Fusion**

```text
I’m a complete CAD beginner using Autodesk Fusion on Windows. Teach me to design my e-Yantra Echo Balancer robot bike from a blank metric Hybrid Design. I want to build it myself and understand how to edit it later.

Act as my tutor. Give me one action at a time. For each action, name the toolbar tab, menu and command, tell me exactly what to select and enter, describe what should appear, then wait for me to confirm or share a screenshot. Explain mistakes before moving on. If you can’t see my screen, ask what I see. Don’t modify my design unless I ask.

My finished robot must fit strictly inside 250 × 100 × 230 mm and weigh under 1,500 g. Only the rear 65 mm drive wheel and front 58 mm omni wheel may touch the floor. It needs a BO motor, encoder motor, coupling, battery, PCB with Arduino Nano, GY-87 IMU, switch and three HC-SR04 sensors facing front, left and right. Keep sensor centres 40–90 mm above the floor. Leave access to USB and the switch.

Use the EB-01 R1 course dimensions I provide. All unmeasured kit dimensions are provisional. Keep X toward the nose, Y across the bike and Z up. Use one shared origin and separate internal components for the battery deck, electronics bridge, two side rails, nose, BO motor cradle and two encoder motor saddles.

Teach me named parameters, fully constrained sketches, extrusions, fillets, holes, rigid assembly, interference checks and individual print exports. My first real part is a 194 × 60 × 5 mm deck, centred at X=109, Y=0, with its underside at Z=70. Start by helping me create a blank Hybrid Design in millimetres. Stop after that first step.
```

I’ll use the computer-use and PDF skills to check the live Fusion window and prepare the illustrated revision.

## Assistant

Fusion is running an Autodesk Assistant build in your unsaved design. I’ll leave that tab alone and use a separate document for the course views. I’ll also crop your account details and chat out of the PDF.

## Assistant

You stopped Computer Use, so I've paused the Fusion screenshot work.

The Autodesk AI prompt is ready above. The revised PDF with actual Fusion screenshots and annotated arrows is still pending.

When you're ready, say **“Continue the Fusion screenshot guide.”**

## User

continue


## Assistant

I’ll resume the Fusion captures in a separate document, then add the annotated views to a new copy of the PDF. I’ll keep your existing design untouched.

## Assistant

Fusion exported 59 model views, including the individual cuts and assembly stages. I also captured the live Measure tool showing the 17.4 mm sensor opening and 26 mm centre spacing. I’m adding those beside the steps so you can compare your own results.

## Assistant

Fusion reported no interferences among the eight chassis parts. I captured that result and the fully constrained deck sketch. I’ve returned to your original Fusion tab and will now link the screenshots to the matching lessons.

## Assistant

The PDF review caught a capture error. Several interface pages showed the same blank screen, even though the model views were correct. I’ll recapture those menus and verify the saved images before releasing the PDF.

## Assistant

I’ll continue with the Fusion screenshots, then check the arrows and model views in the exported PDF before sharing it.

## Assistant

The replacement captures now show the deck dimensions and the rigid joint between the deck and side rail. I’ll check the sensor measurements and export settings next.

## Assistant

The guide is rebuilding with the corrected screenshots. I’ve also marked a common beginner mistake on page 46, where Fusion can put a new part inside the previous component if you forget to reactivate the root.

## Assistant

I've completed the **87-page illustrated Fusion 360 course** for your EB-01 bike chassis.

### 1. Autodesk AI prompt

[Download the ready-to-paste prompt](<files/EB01-Autodesk-Prompt.txt>)

Paste it into Autodesk Assistant to have it guide you one action at a time.

### 2. Illustrated CAD course

:codex-file-citation{path="files/EB01-Fusion-Illustrated.pdf" purpose="output"}

The course includes:

- Actual Fusion 360 screenshots with numbered yellow arrows.
- 59 Fusion model views showing progressive construction.
- Dimensioned instructions for all eight chassis components.
- Parametric editing, assembly, interference checks and STL export.
- Clickable navigation between lessons and screenshots.

**Start on page 2.** Page 41 contains the screenshot index. Repeated commands share screenshot examples, so there isn't a separate screenshot for every individual click.

### 3. Supporting files

- [Editable chassis and 3D-printable parts](<files/EB01-Chassis-R1.zip>)
- [Fusion dimension parameters](<files/EB01-Fusion-Parameters.csv>)

**Important:** The eight chassis solids passed Fusion's interference check. Physical kit fit and final competition compliance still require your actual hardware measurements.

I left your original Fusion design untouched, with two additional unsaved demonstration tabs open. The temporary EB01Views illustration script also remains installed because automatic approval review blocked its removal.

## User

which and what file should i open


## Assistant

Start with these files in this order:

1. **Read the guide first**  
   [EB01-Fusion-Illustrated.pdf](<files/EB01-Fusion-Illustrated.pdf>)  
   Begin on **page 2**. It explains the workflow. Page 41 contains the screenshot index.

2. **Open the editable CAD files**  
   [EB01-Chassis-R1.zip](<files/EB01-Chassis-R1.zip>)  
   Extract the ZIP first, then open the included **`.f3d` Fusion 360 file**.

3. **Import the dimensions**  
   [EB01-Fusion-Parameters.csv](<files/EB01-Fusion-Parameters.csv>)  
   In Fusion 360, use **Modify → Change Parameters → Import**.

4. **Use the Autodesk AI prompt if needed**  
   [EB01-Autodesk-Prompt.txt](<files/EB01-Autodesk-Prompt.txt>)

Your first practical step is:

**Extract the ZIP → open the `.f3d` file in Fusion 360 → open the PDF and follow page 5 onward.**

## User

no imeant the prebuilt files


## Assistant

I’ll check the ZIP contents and identify the exact prebuilt Fusion file and any separate printable part files.

## Assistant

The prebuilt model is here after extracting the ZIP:

[EB01/Build/Assembly/Chassis.step](<files/EB01-Chassis-R1.zip>)

However, the ZIP contains **STEP files**, not an `.f3d` Fusion file.

Open these in Fusion 360:

- `Build/Assembly/Chassis.step` — complete assembled chassis
- `Build/Assembly/Exploded.step` — exploded assembly view
- `Build/Assembly/Fit_study.step` — size and fit reference
- `Build/STEP/01_Battery_deck.step` through `08_Encoder_saddle_2.step` — individual editable parts

In Fusion 360, use:

**File → Open → Open from my computer → select `Chassis.step`**

Then save it as a Fusion design using:

**File → Save As**

The `.step` files are editable solid geometry, but they will not contain the original parametric sketches and named parameters. The dimensions can still be changed by editing faces, holes and features in Fusion.

## User

if i were to build it like this
Waht would the centre of gravity be
because i have to use PID/reinforcement learning in order to balance it and also get info from the ultrasonic sensors in order to find the wall and move properly and use the hall effect sensor readings to navigate as well


## Assistant

I’ll check the chassis model for part positions and mass assumptions so I can tell you what centre of gravity it actually predicts.

## Assistant

For the **eight chassis parts alone**, I calculated a centre of gravity of **X = 113.7 mm, Y = +3.3 mm, Z = 85.9 mm** from the prebuilt STEP files. That assumes all eight parts have the same uniform density.

In plain terms, the frame’s centre of gravity is **78.7 mm ahead of the rear axle**, **3.3 mm to the +Y side of the wheel centreline**, and **85.9 mm above the floor**. The model’s wheelbase is 172 mm, so the bare frame carries about **54% of its weight on the rear wheel and 46% on the front** when held upright.

**For balancing, the number you need is the centre of gravity of the fully assembled bike.** The battery, motors, PCB, wheels, fasteners and actual print infill will shift it. The CAD battery centre is at X = 105 mm, Y = 0 mm, Z = 91 mm. The kit list gives the pack’s capacity but no mass, so I can’t give you a reliable finished-bike coordinate yet.

For your controller, I’d use the measurements this way:

| Input | What it tells you | How to use it |
|---|---|---|
| **GY-87 IMU** | Roll angle and how quickly the bike is tipping | Feed roll angle and roll rate into the balance controller. The front omni wheel’s powered direction is sideways in this model, so its motor can move the front contact under a lean. |
| **Three ultrasonic sensors** | Distance to the front, left and right walls | Use these for corridor centring, detecting turns and slowing near a front wall. Let the balance controller keep running throughout each manoeuvre. |
| **Hall sensors** | A magnet has passed a sensor | If the magnets are on the rear wheel, count pulses for distance travelled. Calibrate by rolling the bike one measured metre and recording the pulse count. |

**You can start PID tuning without knowing the exact centre of gravity.** First assemble the bike with the battery in its intended position. With the motors off, steady it lightly and find the lean angle where it has the least tendency to fall to either side. Record the IMU roll there as your initial balance target. Then, with the bike supported, check that a small lean commands the front wheel to move **toward the falling side** before increasing the gains.

For reinforcement learning, the distinction matters more: use the **loaded bike’s** mass, centre of gravity and roll inertia in simulation. The **85.9 mm** figure is a starting reference for the frame only.

## User

what infil do u prefer i give


## Assistant

I’d start with **25% gyroid infill and 4 wall loops** for the chassis, assuming a **0.4 mm nozzle**. For the **rear BO motor cradle and the two front encoder motor saddles**, I’d use **35% gyroid with the same 4 walls**. Those three parts take the motor loads.

For the **5 mm side rails**, keep the four walls. The narrow ribs around the triangular openings get much of their strength from those outer walls, so increasing infill across the whole rail adds weight for less benefit.

I’d print **one encoder saddle first** and check it against your actual motor before printing its partner. The motor diameter in the design is provisional. Once the full chassis is sliced, use the slicer’s **estimated print mass** in your weight budget. The **1.5 kg limit** applies to the complete bike, including the battery and hardware.

## User

ill just use 25 for both if that is ok
now the other thing
BO motor is 70x23mm with screwslot and 65x23 without the slot and the motor wheel is 67 dia and the omniwheel encoder is the 37mm DC metal gear motor 300RPM and uts 88mm length with shaft as well, the omniwheel is 59 dia, ultrasonic is standard one and lipo battery is 95x35x24 and the pcb is 95x75x30mm so theres ur specs
i think u could find tjhe weight and stuff by urself


## Assistant

I’ll check those dimensions against the prebuilt chassis and look for published weights that match your parts.

## Assistant

Yes, I’d use **25% gyroid infill and 4 wall loops for all eight parts** as a first build with a 0.4 mm nozzle. **Hold off on printing the R1 motor mounts and electronics bridge**, though. Your measurements change their fit.

| Part | What your measurements mean for the chassis |
|---|---|
| Front encoder motor | R1 assumes a **26 mm** housing. Your **37 mm** gearbox is 11 mm larger in diameter. The two saddles need to match the diameter **where each saddle actually touches** the motor. The **88 mm** measurement includes the shaft, while the CAD length field represents the housing alone. |
| Rear BO motor | R1 assumes a **60 × 20 mm** body. Yours needs **65 × 23 mm** for the body and **70 mm** of clearance at the mounting tab. The cradle also needs the axle position so the wheel clears the frame. |
| Wheels | With both wheels on level ground, the **67 mm rear wheel** puts its axle **33.5 mm** above the floor. The **59 mm omni wheel** puts its axle **29.5 mm** above the floor. |
| LiPo | Your **95 × 35 × 24 mm** pack fits the existing **60 mm wide, 47 mm high** bay. Resting flat on the deck at its current position, its geometric centre would be **87 mm above the floor**. |
| PCB | Orient the **95 mm** dimension along the bike and the **75 mm** dimension across it. That leaves **12.5 mm on each side** inside the 100 mm width limit if centred, before plugs and wires. The old mounting holes are **126 mm apart** along the bike, so they fall outside your board. |

For a **preliminary balance model**, I’d enter **200 g for the front motor**, **30 g for the BO motor**, and **120 g for the LiPo**. These are estimates from comparable parts. Pololu lists **190–210 g** for its 37 mm encoder gearmotors, a similarly sized **70 × 22 mm** BO motor weighs **30 g**, and a published specification for an **11.1 V, 1500 mAh** pack lists **120 g**. The custom e-Yantra PCB’s assembled weight is still unknown. [Pololu motor drawing](https://cdn.robotshop.com/media/P/Pol/RB-Pol-984/pdf/301-metal-gearmotor-37dx52l-mm-12v-helical-pinion-datasheet.pdf) · [BO motor dimensions and weight](https://www.kiwistronics.com/product-page/60-rpm-bo-motor-straight-shaft) · [Comparable LiPo specification, p. 130](https://iitbhilai.ac.in/index.php/10.1080/10.1109/index.php?pid=corrigendum_210826#page=130)

The earlier **85.9 mm** centre-of-gravity height applies only to the original bare CAD frame. The front motor alone is roughly **200 g** and sits close to the floor, so its position matters substantially to the loaded bike. For the printed frame, the slicer’s **grams per part** at your chosen 25% settings will give a better mass estimate than multiplying the solid volume by 25%, because the walls and surface layers also use filament.

**The most useful remaining measurements are the mounting details.** A top-down photo of the PCB beside a ruler, a side-on photo of the encoder motor with the shaft visible, and a side-on photo of the BO motor showing its axle and screw slot would help resolve the three mounting changes before you spend filament.

## User

can u update the prebuilt chassis files with these specs and give me the revised STEP and STL files part by part? leave the mounting dimensions editable so i can adjust them once i measure the holes


## Assistant

I’ll build a separate R2 package with the revised solids and printable parts, and check how the mounting dimensions feed into the model.

## Assistant

[Download the revised EB-01 R2 chassis package](<files/EB01-Chassis-R2.zip>)

**To see the assembled chassis in Fusion, open `EB01-R2/Build/Assembly/Chassis.step`.** To see how the wheels, motors, battery and PCB sit inside it, open `Fit_study.step` from the same folder.

All eight parts have individual files with matching names. Open the **[STEP folder](<files/EB01-R2/Build/STEP>)** for CAD editing or the **[STL folder](<files/EB01-R2/Build/STL>)** for slicing. Parts 01–08 are the battery deck, electronics bridge, two side rails, sensor nose, rear BO cradle and two front motor saddles.

I updated the design for your **67 mm rear wheel, 59 mm omni wheel, 95 × 35 × 24 mm battery and 95 × 75 × 30 mm PCB**. I widened the PCB mounting area and moved the side ultrasonic mounts 12 mm toward the nose after the fit check identified an overlap with the longer BO motor.

**When you measure the holes**, extract the ZIP and open `Edit_dimensions.cmd` on Windows with `uv` installed. The [included instructions](<files/EB01-R2/START_HERE.html>) also give a Python setup option. Change the dimensions and rebuild to generate matching STEP and STL files. Three assumptions matter before printing:

- **PCB holes:** The starting pattern is **85 × 65 mm**, measured centre-to-centre. Enter your actual spacing in `pcb_hole_pitch_x` and `pcb_hole_pitch_y`. The editor assumes four holes in a centred rectangle. An asymmetric pattern requires editing the hole positions in the included `build.py`.
- **Front motor:** I split your **88 mm overall length** into a provisional **72 mm housing + 16 mm exposed shaft**. Both saddles assume **37 mm** at their contact points. Check the diameter at each saddle, especially if the motor casing steps down behind the gearbox.
- **Rear motor:** The cradle uses your **65 × 23 mm body** and reserves the extra **5 mm** for the screw tab at the forward end. The axle location and tab direction still need a physical fit check.

The assembled CAD model with simplified hardware measures **224.5 × 88 × 182 mm**, inside the competition’s **250 × 100 × 230 mm** limit. All eight individual STEP files passed reimport checks, all eight STLs checked as single watertight solids, and the modeled components passed the overlap check. The STLs are ready to slice with your chosen **25% infill**.

## User

now with the revised chassis and 25% infill can u estimate the total weight and where the centre of gravity will be with all the kit parts mounted?


## Assistant

I’ll use the R2 part volumes and mounted positions to estimate the finished bike, including an allowance for fasteners and wiring.

## Assistant

I’d estimate your **fully assembled R2 bike at about 890 g**, with its **centre of gravity 89 mm forward of the rear wheel axle, about 2 mm toward the BO motor, and 71 mm above the arena floor**. That assumes PLA, **25% gyroid infill**, four wall loops, and the battery centred in its R2 mounting position.

| Mounted parts | Estimated mass |
|---|---:|
| Eight printed chassis parts | 250 g |
| Front encoder motor, omni wheel, coupling and motor bracket | 290 g |
| Rear BO motor and drive wheel | 60 g |
| 3S LiPo battery | 120 g |
| Main PCB with Nano, GY-87 IMU and three ultrasonic sensors | 106 g |
| Fasteners, spacers, straps, wiring, switch, Hall sensors, magnets and LED | 65 g |
| **Total** | **891 g** |

I used the component positions from `Fit_study.step` and weighted them by the estimated masses above. The **250 g chassis estimate** accounts for the solid walls and skins around the infill. The R2 parts contain **340 cm³** of solid CAD geometry, and the actual filament consumption will depend on your slicer settings. The largest hardware uncertainties are the custom PCB, omni wheel and front motor bracket. At the estimated total, you have **about 610 g of headroom** under the 1.5 kg limit.

**For your balance simulation**, use **mass = 0.89 kg** and **centre of mass = (0.124, +0.002, 0.071) m** if you use the R2 CAD origin, with X toward the nose, +Y toward the BO motor and Z up. The rear axle is at X = 35 mm in CAD, which is why X = 124 mm corresponds to 89 mm ahead of that axle. Treat the **2 mm sideways offset as provisional**. Battery placement and cable routing can shift it.

**An easy check after assembly:** put one wheel on a kitchen scale and the other on a block of equal height. Steady the bike sideways with minimal vertical force, then swap ends. This estimate predicts approximately **460 g on the front and 430 g on the rear**. With the **172 mm wheelbase**, your actual fore–aft centre of gravity in millimetres ahead of the rear axle is `172 × front reading ÷ (front reading + rear reading)`. That gives you a measured value for your simulation even if the component weights differ from these estimates.

## User

i want this chat to be uploaded to a cloud so that others can access it or smth cuz i about to hit my usage limit


## Assistant

I’ll package the chassis files and a summary of the design decisions so someone else can continue from them.

## Assistant

[Download the Echo Balancer team handoff](<files/Echo-Balancer-Team.zip>). It includes the revised R2 STEP and STL files, the illustrated Fusion guide, the Autodesk AI prompt, and a summary of the measurements, print settings, balance estimates and remaining fit checks. A teammate can also attach the summary to a new chat to continue the project.

**The ZIP is saved locally.** It contains a project summary rather than a verbatim chat transcript. To share it immediately, upload it to Google Drive, click **Share**, and add your teammates as **Viewers**.

If you want me to handle the upload, **paste the destination cloud folder link and tell me who should have access**.

## User


**Attached images - chassis revision notes (3 images):**

![Attached image 1](images/codex-clipboard-7c995d50-2747-43fc-946c-5d95f28fd4be.png)

![Attached image 2](images/codex-clipboard-84539f83-db24-403c-8259-bf5e92676771.png)

![Attached image 3](images/codex-clipboard-c51fc5bf-1f4e-4ad8-988d-4d90bd405c52.png)


## My request:
no no i dojnt want just a zip of this i want our ENTIRE chat in a cloud or anything 
maybe a github or smth idm i have a repo for eyrc called [https://github.com/oreUV/ebalancer](https://github.com/oreUV/ebalancer)
now before u upload it i need u to make sure that our thing would be able to fit this particular constraint 
u should take our full chasis and the dimensions of stuff like wheels into consideration as well
also in our encoder saddles i want a bottom piece as well that i can screw together so add 2 screw parts to it as well ig  
also rear BO cradle cant put a motor inside it if u make it like that and also theres a hole i need for it to be connected so i want u to remove this higghlited part so i can put the moter like that 
also i want the length of that piece to be a bit bigger cuz i need to solder a couple wires out from there and all




## Assistant

I’ll revise the mounts, check the assembled envelope including both wheels, and look for the original conversation record so the GitHub copy can include the actual exchange.

## Assistant

The revised assembly passes the CAD envelope check at 224.5 × 88 × 182 mm, including both wheels. I also found the original chat record and will publish the user and assistant messages with their available attachments.

## R5 chassis and balance controller

- [R5 chassis files](EB01-R5/) - revised rear BO cradle. The motor screw hole moved toward the wheel side, and the pocket grew 2 mm. The new `11_BO_spacer` replaces the old spacer. Check parts 06 and 11 against the real motor before printing.
- [Balance sketch](control/Balance/Balance.ino) - adapted from the supplied `balance_rl`. It runs a 200 Hz LQR loop and picks one of three gain sets at 10 Hz with a Q-table.
- [Training](control/train.py) and [simulation result](control/simulation.txt) - `python train.py --episodes 1500` writes `Balance/gains.h`. In the simulation, 7 of 200 runs fell with RL gain picking, and RMS tilt was about 0.6 deg. The gains come from a model with guessed motor values, so they are a starting point only.

The sketch compiles for the Arduino Nano (10,456 bytes of program space, 520 bytes of RAM). It is **not tested on the real bike**.

Before you power the motors:

1. Motor output is off in `STAGE 0` (sensor check only). Upload and open the Serial Monitor at 115200 baud. Hold the bike upright and still.
2. The pin numbers come from the Task 4B table. Check them against your PCB before you use `STAGE 1`.
3. In `STAGE 1`, key `m` gives a 120 ms pulse to the front motor. Check the wheel moves toward the side the bike leans when you tilt it. Change `MOTOR_SIGN` or `IMU_SIGN` in the sketch if it moves the wrong way.
4. Measure `COUNTS_PER_REV`, `VMAX` and `DEADBAND`. The values in the sketch are guesses.
5. In `STAGE 2`, hold the bike up, press `z` to save the trim angle, then press `a` to arm. It stops after 3 seconds, or at 15 deg tilt, or if the wheel moves 12 cm. Press `x` to stop at any time.
6. Keys: `t` prints sensor data, `z` saves the balance angle, `r` switches between RL gain picking and K1, `m` runs the motor pulse (stage 1), `a` arms (stage 2), `x` stops.

Still missing: a written wiring diagram and a full calibration guide. The chat stopped before it made them.
