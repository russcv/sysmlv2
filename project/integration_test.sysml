package TestSystem {

    // Definitions (Reusable Types)
    part def Pump {
        attribute power;
    }


    // Requirements Definitions
    requirement def REQ-001 {
        doc /* Must control flow */
    }


    // System Usage and Satisfaction
    part testSystem {
        part pump : Pump {
            satisfy REQ-001;
            attribute power = "5kW";
        }
    }

}