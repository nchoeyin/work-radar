import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';

import { formatClockTime } from '../../core/format';
import { SearchResponse, SourceKind } from '../../core/models';
import { SearchService } from '../../services/search.service';
import { HighlightPipe } from '../../shared/highlight-pipe/highlight.pipe';

const ALL_SOURCES: SourceKind[] = ['jira', 'github', 'slack', 'email'];

@Component({
  selector: 'app-search',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink, HighlightPipe],
  templateUrl: './search.component.html'
})
export class SearchComponent implements OnInit {
  private searchService = inject(SearchService);
  private route = inject(ActivatedRoute);
  private router = inject(Router);

  query = '';
  activeSources: SourceKind[] = [];
  result: SearchResponse | null = null;
  loading = false;
  searched = false;

  allSources = ALL_SOURCES;
  formatClockTime = formatClockTime;

  ngOnInit(): void {
    const q = this.route.snapshot.queryParamMap.get('q');
    if (q) {
      this.query = q;
      this.runSearch();
    }
  }

  clearSourceFilter(): void {
    this.activeSources = [];
    if (this.searched) {
      this.runSearch();
    }
  }

  toggleSource(source: SourceKind): void {
    this.activeSources = this.activeSources.includes(source)
      ? this.activeSources.filter((s) => s !== source)
      : [...this.activeSources, source];
    if (this.searched) {
      this.runSearch();
    }
  }

  onSubmit(): void {
    this.router.navigate([], { queryParams: { q: this.query || null }, queryParamsHandling: 'merge' });
    this.runSearch();
  }

  countFor(source: SourceKind | 'all'): number {
    if (!this.result) return 0;
    return source === 'all' ? this.result.counts.all : this.result.counts[source];
  }

  private runSearch(): void {
    const query = this.query.trim();
    if (!query) {
      this.result = null;
      this.searched = false;
      return;
    }
    this.loading = true;
    this.searched = true;
    this.searchService.search(query, this.activeSources).subscribe((result) => {
      this.result = result;
      this.loading = false;
    });
  }
}
