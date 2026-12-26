import { CommonModule } from '@angular/common';
import { Component, HostListener, Input } from '@angular/core';

import { buildSummaryText, downloadItemPdf } from '../../core/export';
import { PriorityFeedItem } from '../../core/models';

@Component({
  selector: 'app-export-menu',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="relative inline-block text-left" (click)="$event.stopPropagation()">
      <button
        type="button"
        (click)="toggle()"
        class="flex items-center gap-1 rounded-lg border border-card-border bg-white px-2.5 py-1.5 text-xs font-medium text-slate-600 hover:border-primary-blue hover:text-primary-blue"
      >
        Export
        <svg class="h-3 w-3" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M5 8l5 5 5-5" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
      </button>
      @if (open) {
        <div class="absolute right-0 z-20 mt-1 w-44 overflow-hidden rounded-lg border border-card-border bg-white py-1 shadow-lg">
          <button
            type="button"
            (click)="copy()"
            class="block w-full px-3 py-2 text-left text-xs font-medium text-slate-700 hover:bg-page-bg"
          >
            {{ copied ? 'Copied to clipboard' : 'Copy summary' }}
          </button>
          <button
            type="button"
            (click)="downloadPdf()"
            class="block w-full px-3 py-2 text-left text-xs font-medium text-slate-700 hover:bg-page-bg"
          >
            Download PDF
          </button>
        </div>
      }
    </div>
  `
})
export class ExportMenuComponent {
  @Input({ required: true }) item!: PriorityFeedItem;

  open = false;
  copied = false;

  @HostListener('document:click')
  closeOnOutsideClick(): void {
    this.open = false;
  }

  toggle(): void {
    this.open = !this.open;
  }

  copy(): void {
    navigator.clipboard.writeText(buildSummaryText(this.item)).then(() => {
      this.copied = true;
      setTimeout(() => {
        this.copied = false;
        this.open = false;
      }, 1200);
    });
  }

  downloadPdf(): void {
    downloadItemPdf(this.item);
    this.open = false;
  }
}
