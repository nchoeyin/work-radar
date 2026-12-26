import jsPDF from 'jspdf';

import { PriorityFeedItem } from './models';
import { formatAge } from './format';

const MARGIN_LEFT = 48;
const CONTENT_WIDTH = 500;
const PAGE_BOTTOM = 760;
const FOOTER_Y = 800;

function statusLine(item: PriorityFeedItem): string {
  if (item.isBlocked) {
    return item.severity ? `Blocked (${item.severity} severity)` : 'Blocked';
  }
  return item.severity ? `${item.severity.charAt(0).toUpperCase()}${item.severity.slice(1)}` : 'Planned';
}

function summaryLines(item: PriorityFeedItem): string[] {
  return [
    `${item.key} — ${item.title}`,
    `Status: ${statusLine(item)}`,
    `Reason: ${item.reason}`,
    `Owner: ${item.owner.name} (${item.owner.role})`,
    `Age: ${formatAge(item.ageHours)}`,
    `Sources: ${item.sources.map((s) => s.label).join(', ') || 'None'}`,
    ...item.sources.map((s) => `  - ${s.label}: ${s.url}`)
  ];
}

export function buildSummaryText(item: PriorityFeedItem): string {
  return summaryLines(item).join('\n');
}

export function buildBulkSummaryText(items: PriorityFeedItem[], label: string): string {
  const header = `Priority feed — ${label} (${items.length} item${items.length === 1 ? '' : 's'})`;
  const exportedAt = `Exported ${new Date().toLocaleString()}`;
  const body = items.map((item) => buildSummaryText(item)).join('\n\n---\n\n');
  return `${header}\n${exportedAt}\n\n${body}`;
}

function addFooter(doc: jsPDF): void {
  doc.setFont('helvetica', 'normal');
  doc.setFontSize(9);
  doc.setTextColor(140);
  doc.text(`Exported from WorkRadar on ${new Date().toLocaleString()}`, MARGIN_LEFT, FOOTER_Y);
}

function ensureSpace(doc: jsPDF, y: number, needed: number): number {
  if (y + needed > PAGE_BOTTOM) {
    doc.addPage();
    return 64;
  }
  return y;
}

function renderItemBlock(doc: jsPDF, item: PriorityFeedItem, startY: number): number {
  let y = ensureSpace(doc, startY, 90);

  doc.setFont('helvetica', 'bold');
  doc.setFontSize(14);
  const titleLines = doc.splitTextToSize(`${item.key} — ${item.title}`, CONTENT_WIDTH);
  doc.text(titleLines, MARGIN_LEFT, y);
  y += titleLines.length * 16 + 6;

  doc.setFontSize(11);
  const rows: [string, string][] = [
    ['Status', statusLine(item)],
    ['Owner', `${item.owner.name} (${item.owner.role})`],
    ['Age', formatAge(item.ageHours)]
  ];
  for (const [rowLabel, value] of rows) {
    y = ensureSpace(doc, y, 18);
    doc.setFont('helvetica', 'bold');
    doc.text(`${rowLabel}:`, MARGIN_LEFT, y);
    doc.setFont('helvetica', 'normal');
    doc.text(value, MARGIN_LEFT + 70, y);
    y += 18;
  }

  y = ensureSpace(doc, y, 20);
  y += 4;
  doc.setFont('helvetica', 'bold');
  doc.text('Reason', MARGIN_LEFT, y);
  y += 16;
  doc.setFont('helvetica', 'normal');
  const reasonLines = doc.splitTextToSize(item.reason, CONTENT_WIDTH);
  y = ensureSpace(doc, y, reasonLines.length * 14);
  doc.text(reasonLines, MARGIN_LEFT, y);
  y += reasonLines.length * 14 + 12;

  if (item.sources.length > 0) {
    y = ensureSpace(doc, y, 16);
    doc.setFont('helvetica', 'bold');
    doc.text('Sources', MARGIN_LEFT, y);
    y += 16;
    doc.setFont('helvetica', 'normal');
    for (const source of item.sources) {
      y = ensureSpace(doc, y, 16);
      doc.text(`${source.label}: ${source.url}`, MARGIN_LEFT, y, { maxWidth: CONTENT_WIDTH });
      y += 16;
    }
  }

  return y + 20;
}

export function downloadItemPdf(item: PriorityFeedItem): void {
  const doc = new jsPDF({ unit: 'pt', format: 'a4' });
  renderItemBlock(doc, item, 64);
  addFooter(doc);
  doc.save(`${item.key}-summary.pdf`);
}

export function downloadBulkPdf(items: PriorityFeedItem[], label: string): void {
  const doc = new jsPDF({ unit: 'pt', format: 'a4' });
  let y = 64;

  doc.setFont('helvetica', 'bold');
  doc.setFontSize(18);
  doc.text(`Priority feed — ${label}`, MARGIN_LEFT, y);
  y += 22;
  doc.setFont('helvetica', 'normal');
  doc.setFontSize(10);
  doc.setTextColor(120);
  doc.text(`${items.length} item${items.length === 1 ? '' : 's'}`, MARGIN_LEFT, y);
  doc.setTextColor(0);
  y += 30;

  for (const item of items) {
    y = renderItemBlock(doc, item, y);
  }

  addFooter(doc);
  doc.save(`priority-feed-${label.toLowerCase().replace(/\s+/g, '-')}.pdf`);
}
