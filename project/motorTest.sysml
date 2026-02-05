package motor_test {

  // Parts and Components
  part motor {
    type: component;
    properties {
      voltage: "12vdc";
    }
    satisfies {
      REQ-001;
    }
  }

  // Requirements
  requirement REQ-001 "Motor shall operate on 12VDC" {
    doc: "";
    satisfied_by {
      motor;
    }
  }

  // Requirement-to-Part Mappings
  relationships {
    REQ-001 satisfied_by [motor];
  }

}