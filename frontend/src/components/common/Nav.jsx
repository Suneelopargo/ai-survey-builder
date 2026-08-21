import React from "react";

export function Nav({ icon, text, active, onClick }) {
  return (
    <button className={active ? "nav active" : "nav"} onClick={onClick}>
      {React.cloneElement(icon, { size: 16 })}
      {text}
    </button>
  );
}

export default Nav;
