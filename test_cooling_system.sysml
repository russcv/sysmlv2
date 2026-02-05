package CoolingSystem {

  // Parts and Components
  part Pump {
    type: Component;
    properties {
      capacity: "50L";
      voltage: "12V";
    }
    satisfies {
      REQ-001;
      REQ-002;
    }
  }
  part Motor {
    type: Component;
    properties {
      power: "100W";
      rpm: "3000";
    }
    satisfies {
      REQ-003;
    }
  }
  part Reservoir {
    type: Assembly;
    properties {
      volume: "100L";
    }
    satisfies {
      REQ-001;
      REQ-004;
    }
  }

  // Requirements
  requirement REQ-001 "Cooling System" {
    doc: "Provide cooling fluid circulation through the system";
    satisfied_by {
      Pump;
      Reservoir;
    }
  }
  requirement REQ-002 "Pressure Control" {
    doc: "Maintain system pressure between 20-30 PSI";
    satisfied_by {
      Pump;
    }
  }
  requirement REQ-003 "Drive System" {
    doc: "Provide motor power for fluid circulation";
    satisfied_by {
      Motor;
    }
  }
  requirement REQ-004 "Thermal Storage" {
    doc: "Store cooling fluid at optimal temperature";
    satisfied_by {
      Reservoir;
    }
  }

  // Requirement-to-Part Mappings
  relationships {
    REQ-001 satisfied_by [Pump, Reservoir];
    REQ-002 satisfied_by [Pump];
    REQ-003 satisfied_by [Motor];
    REQ-004 satisfied_by [Reservoir];
  }

}