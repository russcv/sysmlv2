package VehicleSystem {

  // Parts and Components
  part Engine {
    type: Component;
    properties {
      displacement: "3.0L";
      fuel_type: "Gasoline";
      max_rpm: "6000";
    }
    satisfies {
      REQ-PERF-001;
      REQ-COMPAT-001;
      REQ-SAFETY-001;
    }
  }
  part Transmission {
    type: Component;
    properties {
      type_name: "Automatic";
      gears: "6";
    }
    satisfies {
      REQ-TRANS-001;
      REQ-COMPAT-001;
    }
  }
  part Chassis {
    type: Assembly;
    properties {
      material: "Steel";
      weight: "500kg";
    }
    satisfies {
      REQ-STRUCT-001;
      REQ-COMPAT-001;
      REQ-SAFETY-001;
    }
  }

  // Requirements
  requirement REQ-PERF-001 "High Performance" {
    doc: "Engine must deliver maximum power of 250 HP at 5500 RPM";
    satisfied_by {
      Engine;
    }
  }
  requirement REQ-TRANS-001 "Smooth Transmission" {
    doc: "Transmission must provide smooth gear shifts without jerking";
    satisfied_by {
      Transmission;
    }
  }
  requirement REQ-STRUCT-001 "Structural Integrity" {
    doc: "Chassis must support all vehicle components safely";
    satisfied_by {
      Chassis;
    }
  }
  requirement REQ-COMPAT-001 "Component Compatibility" {
    doc: "All components must work together as an integrated vehicle";
    satisfied_by {
      Engine;
      Transmission;
      Chassis;
    }
  }
  requirement REQ-SAFETY-001 "Safety Standards" {
    doc: "Vehicle must meet all international safety regulations";
    satisfied_by {
      Chassis;
      Engine;
    }
  }

  // Requirement-to-Part Mappings
  relationships {
    REQ-PERF-001 satisfied_by [Engine];
    REQ-TRANS-001 satisfied_by [Transmission];
    REQ-STRUCT-001 satisfied_by [Chassis];
    REQ-COMPAT-001 satisfied_by [Engine, Transmission, Chassis];
    REQ-SAFETY-001 satisfied_by [Chassis, Engine];
  }

}