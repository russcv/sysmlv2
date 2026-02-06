package motorTest {

    // Definitions (Reusable Types)
    part def motor {
    }


    // Requirements Definitions
    requirement def REQ-001 {
        doc /*  */
    }

    requirement def REQ-002 {
        doc /* enclosure is the box subassembly */
    }


    // System Usage and Satisfaction
    part motorTest {
        part motor : motor {
            satisfy REQ-001;
            satisfy REQ-002;
        }
    }

}