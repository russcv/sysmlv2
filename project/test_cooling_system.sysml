package CoolingSystem {

    // Definitions (Reusable Types)
    part def Pump {
        attribute capacity;
        attribute voltage;
    }

    part def Motor {
        attribute power;
        attribute rpm;
    }

    part def Reservoir {
        attribute volume;
    }


    // Requirements Definitions
    requirement def REQ-001 {
        doc /* Provide cooling fluid circulation through the system */
    }

    requirement def REQ-002 {
        doc /* Maintain system pressure between 20-30 PSI */
    }

    requirement def REQ-003 {
        doc /* Provide motor power for fluid circulation */
    }

    requirement def REQ-004 {
        doc /* Store cooling fluid at optimal temperature */
    }


    // System Usage and Satisfaction
    part coolingSystem {
        part pump : Pump {
            satisfy REQ-001;
            satisfy REQ-002;
            attribute capacity = "50L";
            attribute voltage = "12V";
        }
        part motor : Motor {
            satisfy REQ-003;
            attribute power = "100W";
            attribute rpm = "3000";
        }
        part reservoir : Reservoir {
            satisfy REQ-001;
            satisfy REQ-004;
            attribute volume = "100L";
        }
    }

}