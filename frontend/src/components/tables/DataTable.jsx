import React, { useState, useRef } from "react";
import { BarChart3 } from "lucide-react";
import { AgGridReact } from "ag-grid-react";
import * as XLSX from "xlsx";
import { ActionMenu } from "../modals/ActionMenu.jsx";
import { renderText } from "../../utils/formatters.js";

export function DataTable({ columns, children }) {
  const rowElements = React.Children.toArray(children?.props?.children || []);
  const rowData = rowElements.map((row, index) => {
    const cells = React.Children.toArray(row.props.children);
    return Object.fromEntries(
      cells
        .map((cell, cellIndex) => [`column${cellIndex}`, cell.props?.children ?? null])
        .concat([["rowId", index]])
    );
  });

  const columnDefs = columns.map((column, index) => ({
    field: `column${index}`,
    headerName: column,
    flex: index === 0 ? 2 : 1,
    minWidth: index === columns.length - 1 ? 260 : index === 0 ? 280 : 130,
    sortable: true,
    filter: true,
    resizable: true,
    cellRenderer: (params) =>
      column === "Actions" ? <ActionMenu>{params.value}</ActionMenu> : params.value,
    getQuickFilterText: (params) => renderText(params.value),
  }));

  const [quickFilter, setQuickFilter] = useState("");
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);
  const gridRef = useRef(null);

  const filteredRows = quickFilter.trim()
    ? rowData.filter((row) =>
        columns.some((_, index) =>
          renderText(row[`column${index}`])
            .toLowerCase()
            .includes(quickFilter.trim().toLowerCase())
        )
      )
    : rowData;

  const pageCount = Math.max(1, Math.ceil(filteredRows.length / pageSize));
  const currentPage = Math.min(page, pageCount);
  const visibleRows = filteredRows.slice((currentPage - 1) * pageSize, currentPage * pageSize);

  function updateSearch(value) {
    setQuickFilter(value);
    setPage(1);
    gridRef.current?.api?.setGridOption("quickFilterText", "");
  }

  function exportCsv() {
    gridRef.current?.api?.exportDataAsCsv({ fileName: "survey-data.csv" });
  }

  function exportXlsx() {
    const rows = rowData.map((row) =>
      Object.fromEntries(columns.map((column, index) => [column, renderText(row[`column${index}`])]))
    );
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, XLSX.utils.json_to_sheet(rows), "Responses");
    XLSX.writeFile(workbook, "survey-data.xlsx");
  }

  return (
    <div className="grid-shell">
      <div className="grid-toolbar">
        <div className="grid-search">
          <BarChart3 size={15} />
          <input
            value={quickFilter}
            onChange={(e) => updateSearch(e.target.value)}
            placeholder="Search all columns..."
          />
        </div>
        <div className="grid-tools">
          <span>
            {filteredRows.length} of {rowData.length} records
          </span>
          <button className="btn secondary small" onClick={exportCsv}>
            Export CSV
          </button>
          <button className="btn secondary small" onClick={exportXlsx}>
            Export XLSX
          </button>
        </div>
      </div>
      <div className="ag-theme-quartz professional-grid">
        <AgGridReact
          ref={gridRef}
          rowData={visibleRows}
          columnDefs={columnDefs}
          getRowId={(params) => String(params.data.rowId)}
          pagination={false}
          animateRows={true}
          domLayout="autoHeight"
          rowHeight={68}
          headerHeight={42}
          suppressCellFocus={true}
        />
      </div>
      <div className="grid-pagination">
        <span>
          Showing {filteredRows.length ? (currentPage - 1) * pageSize + 1 : 0}–
          {Math.min(currentPage * pageSize, filteredRows.length)} of {filteredRows.length}
        </span>
        <div>
          <label>
            Rows{" "}
            <select
              value={pageSize}
              onChange={(e) => {
                setPageSize(Number(e.target.value));
                setPage(1);
              }}
            >
              <option value="10">10</option>
              <option value="25">25</option>
              <option value="50">50</option>
            </select>
          </label>
          <button
            className="btn secondary small"
            disabled={currentPage === 1}
            onClick={() => setPage(currentPage - 1)}
          >
            Previous
          </button>
          {Array.from({ length: pageCount }, (_, index) => (
            <button
              key={index}
              className={`page-number ${currentPage === index + 1 ? "active" : ""}`}
              onClick={() => setPage(index + 1)}
            >
              {index + 1}
            </button>
          ))}
          <button
            className="btn secondary small"
            disabled={currentPage === pageCount}
            onClick={() => setPage(currentPage + 1)}
          >
            Next
          </button>
        </div>
      </div>
    </div>
  );
}

export default DataTable;
