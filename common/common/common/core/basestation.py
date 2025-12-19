import logging

logger = logging.getLogger('core')


class SiteBuilder:
    def __init__(self, site):
        self.site = site

    def build(self):
        logger.warning(f'No builder implemented for site={self.site.id}')
        self._content()
        return []

    def _content(self):
        logger.info(f'Site state: {self.site}')
        node_ids = [node.id for node in self.site.nodes]
        components = [
            (node.id, [component.id for component in node.components])
            for node in [self.site.get_node(node_id) for node_id in node_ids]
        ]
        _components = [
            [component for component in node.components]
            for node in [self.site.get_node(node_id) for node_id in node_ids]
        ]
        logger.info(f'Nodes: {node_ids}')
        logger.info(f'Components: {[component for component in _components]}')

    def _databuild(self):
        node_ids = [node.id for node in self.site.nodes]
        components = [
            (node.id, [component.databuild for component in node.components])
            for node in [self.site.get_node(node_id) for node_id in node_ids]
        ]
        return components


class SiteContainer(list):
    def __repr__(self):
        return f'<SiteContainer sites={[x.id for x in self]}>'

    def __contains__(self, site_id):
        site_ids = [x.id for x in self]
        return site_id in site_ids

    def get_site(self, site_id):
        for site in self:
            if site.id == site_id:
                return site
        return None

    def build(self):
        for site in self:
            yield site.build()


class Site:
    def __init__(self, id, builder=SiteBuilder):
        self.id = id
        self.builder = builder
        self.nodes = []

    def __repr__(self):
        return f'<Site id={self.id} nodes={self.nodes}>'

    def __contains__(self, node_id):
        node_ids = [x.id for x in self.nodes]
        return node_id in node_ids

    def add_node(self, node):
        self.nodes.append(node)

    def get_node(self, node_id):
        for node in self.nodes:
            if node.id == node_id:
                return node
        return None

    def build(self):
        builder = self.builder(self)
        output = builder.build()
        return output


class Node:
    def __init__(self, id, technology=0):
        self.id = id
        self.components = []
        self.technology = technology

    def __repr__(self):
        return f'<Node id={self.id} components={len(self.components)}>'

    def __contains__(self, component_id):
        component_ids = [x.id for x in self.components]
        return component_id in component_ids

    def add_component(self, component):
        self.components.append(component)

    def get_component(self, component_id):
        for component in self.components:
            if component.id == component_id:
                return component
        return None


class Component:
    def __init__(self, id, databuild={}, domain=None):
        self.id = id
        self.databuild = databuild
        self.domain = domain

    def __repr__(self):
        return f'<Component id={self.id} domain={self.domain}>'
