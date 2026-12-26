import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_BASE_URL } from '../core/config';
import { SearchResponse, SourceKind } from '../core/models';

@Injectable({ providedIn: 'root' })
export class SearchService {
  private http = inject(HttpClient);

  search(query: string, sources?: SourceKind[]): Observable<SearchResponse> {
    const params: Record<string, string> = { q: query };
    if (sources && sources.length > 0) {
      params['sources'] = sources.join(',');
    }
    return this.http.get<SearchResponse>(`${API_BASE_URL}/search`, { params });
  }
}
