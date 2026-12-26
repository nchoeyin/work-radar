import { Pipe, PipeTransform } from '@angular/core';

function escapeHtml(value: string): string {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function escapeRegExp(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

@Pipe({ name: 'highlight', standalone: true })
export class HighlightPipe implements PipeTransform {
  transform(value: string, query: string | null | undefined): string {
    const escaped = escapeHtml(value);
    if (!query || !query.trim()) {
      return escaped;
    }
    const pattern = new RegExp(`(${escapeRegExp(query.trim())})`, 'ig');
    return escaped.replace(pattern, '<mark class="rounded bg-amber-200 px-0.5">$1</mark>');
  }
}
