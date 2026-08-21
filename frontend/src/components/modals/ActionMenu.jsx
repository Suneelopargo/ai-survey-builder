import React, { useState } from "react";
import { createPortal } from "react-dom";

export function ActionMenu({ children }) {
  const [open, setOpen] = useState(false);
  const [position, setPosition] = useState({ top: 0, left: 0 });

  function toggle(event) {
    const rect = event.currentTarget.getBoundingClientRect();
    setPosition({
      top: rect.bottom + 6,
      left: Math.max(8, rect.right - 170),
    });
    setOpen(!open);
  }

  return (
    <div className="action-menu">
      <button
        className="action-menu-trigger"
        aria-label="Open row actions"
        onClick={toggle}
      >
        ⋮
      </button>
      {open &&
        createPortal(
          <div
            className="action-menu-popover"
            style={{ top: position.top, left: position.left }}
            onMouseLeave={() => setOpen(false)}
          >
            {children}
          </div>,
          document.body
        )}
    </div>
  );
}

export default ActionMenu;
